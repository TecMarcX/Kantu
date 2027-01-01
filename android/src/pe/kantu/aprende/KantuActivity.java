package pe.kantu.aprende;

import android.app.Activity;
import org.json.JSONObject;
import android.os.*;
import android.content.*;
import android.content.res.*;
import android.graphics.*;
import android.graphics.drawable.GradientDrawable;
import android.view.*;
import android.widget.*;
import android.net.Uri;
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.util.concurrent.*;

abstract class KantuActivity extends Activity {
    // Localizamos únicamente la aplicación. No se cambian las preferencias del teléfono.
    @Override protected void attachBaseContext(Context contexto){
        Configuration ajustes=new Configuration(contexto.getResources().getConfiguration());
        ajustes.setLocale(java.util.Locale.forLanguageTag("es-PE"));
        super.attachBaseContext(contexto.createConfigurationContext(ajustes));
    }
    static final int INK = 0xff152f3a, GREEN = 0xff086b5d, PAPER = 0xfffafcfb, NIGHT = 0xff112128;
    final ExecutorService io = Executors.newSingleThreadExecutor();
    private static final int SAVE_FILE=507;
    private String exportAsset, exportText;
    private boolean drawing;
    FrameLayout frame;
    boolean dark;
    int dp(int value){ return Math.round(getResources().getDisplayMetrics().density*value); }
    boolean alive(){ return !isFinishing() && !isDestroyed(); }
    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        try (InputStream in=getAssets().open("descargas.json");ByteArrayOutputStream body=new ByteArrayOutputStream()) {
            transfer(in,body);
            publications=new JSONObject(body.toString("UTF-8"));
        }catch(Exception e){publications=new JSONObject();}
        if (state!=null) {exportAsset=state.getString("asset");exportText=state.getString("text");drawing=state.getBoolean("drawing",false);}
        frame=new FrameLayout(this);
        if (Build.VERSION.SDK_INT>=30) getWindow().setDecorFitsSystemWindows(false);
        setContentView(frame);
        if (Build.VERSION.SDK_INT>=30) {
            frame.setOnApplyWindowInsetsListener((v,wi)->{
                Insets safe=wi.getInsets(WindowInsets.Type.systemBars()|WindowInsets.Type.displayCutout()|WindowInsets.Type.ime());
                v.setPadding(safe.left,safe.top,safe.right,safe.bottom);
                return WindowInsets.CONSUMED;
            });
            frame.requestApplyInsets();
        }
        systemTheme(getSharedPreferences("reader",0).getBoolean("night",false));
    }
    void systemTheme(boolean isDark){
        dark=isDark;
        int bg=dark?NIGHT:PAPER;
        frame.setBackgroundColor(bg);
        getWindow().setStatusBarColor(bg);
        getWindow().setNavigationBarColor(dark?NIGHT:Color.WHITE);
        if (Build.VERSION.SDK_INT>=30) {
            WindowInsetsController controller=getWindow().getInsetsController();
            int appearance=WindowInsetsController.APPEARANCE_LIGHT_STATUS_BARS|WindowInsetsController.APPEARANCE_LIGHT_NAVIGATION_BARS;
            if(controller!=null) controller.setSystemBarsAppearance(dark?0:appearance,appearance);
        } else {
            View decor=getWindow().getDecorView();
            decor.setSystemUiVisibility(dark?View.SYSTEM_UI_FLAG_VISIBLE:
                View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR|View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR);
        }
    }
    int surface(){return dark?NIGHT:Color.WHITE;}
    int ink(){return dark?0xfff4faf8:INK;}
    TextView label(String title,int size,boolean bold){
        TextView t=new TextView(this);t.setText(title);t.setGravity(Gravity.CENTER_VERTICAL);t.setTextSize(size);
        t.setTypeface(Typeface.create(bold?"sans-serif-medium":"sans-serif",Typeface.NORMAL));t.setTextColor(ink());
        return t;
    }
    TextView command(String title,String description,View.OnClickListener onClick){
        TextView v=label(title,15,true);v.setGravity(Gravity.CENTER);v.setTextColor(dark?0xff89e8d4:GREEN);
        v.setContentDescription(description);v.setMinHeight(dp(48));v.setMinWidth(dp(48));v.setPadding(dp(6),0,dp(6),0);
        android.util.TypedValue val=new android.util.TypedValue();
        getTheme().resolveAttribute(android.R.attr.selectableItemBackground,val,true);v.setBackgroundResource(val.resourceId);
        v.setOnClickListener(onClick);v.setFocusable(true);
        return v;
    }
    ImageButton icon(int drawable,String desc,View.OnClickListener action){
        ImageButton v=new ImageButton(this);v.setImageResource(drawable);v.setColorFilter(ink());
        v.setContentDescription(desc);v.setPadding(dp(12),dp(12),dp(12),dp(12));
        v.setMinimumWidth(dp(48));v.setMinimumHeight(dp(48));
        android.util.TypedValue val=new android.util.TypedValue();getTheme().resolveAttribute(android.R.attr.selectableItemBackground,val,true);
        v.setBackgroundResource(val.resourceId);v.setOnClickListener(action);return v;
    }
    LinearLayout bar(){
        LinearLayout v=new LinearLayout(this);v.setGravity(Gravity.CENTER_VERTICAL);v.setPadding(dp(4),0,dp(4),0);v.setBackgroundColor(surface());return v;
    }
    LinearLayout topBar(String title,String asset){
        LinearLayout top=bar();
        top.addView(icon(R.drawable.back,"Volver",v->finish()));
        TextView titleView=label(title,16,true);titleView.setPadding(dp(5),dp(4),dp(6),dp(4));
        titleView.setMaxLines(2);titleView.setEllipsize(android.text.TextUtils.TruncateAt.END);
        top.addView(titleView,new LinearLayout.LayoutParams(0,-2,1f));
        top.addView(icon(R.drawable.save,"Guardar una copia",v->saveAsset(asset,title)));
        return top;
    }
    void toast(String message) {
        runOnUiThread(()->{if(alive())Toast.makeText(this,message,Toast.LENGTH_SHORT).show();});
    }
    private JSONObject publications;
    boolean remote(String asset){return asset!=null && publications.has(asset);}
    File localKit(String asset){return new File(getFilesDir(),publications.optJSONObject(asset).optString("file"));}
    boolean kitReady(String asset){return remote(asset)&&localKit(asset).length()==publications.optJSONObject(asset).optLong("size");}
    String storageInfo() {
        try{
            JSONObject state=new JSONObject(),available=new JSONObject();
            long size=0;
            java.util.Iterator<String> keys=publications.keys();
            while(keys.hasNext()){
                String key=keys.next();
                if(kitReady(key)){long length=localKit(key).length();size+=length;available.put(key,length);}
            }
            state.put("downloads",available);
            state.put("used",size);
            state.put("apk",new File(getApplicationInfo().sourceDir).length());
            state.put("free",getFilesDir().getUsableSpace());
            return state.toString();
        }catch(Exception e){return "{}";}
    }
    boolean removeDocument(String key){
        if(!remote(key))return false;
        File file=localKit(key);
        if(file.exists()&&!file.delete())return false;
        getSharedPreferences("reader",0).edit().remove(key).apply();
        return true;
    }
    // Las publicaciones externas solo se solicitan desde la acción explícita del lector.
    File kit(String asset) throws IOException {
        synchronized(KantuActivity.class){
            if(!remote(asset))throw new IOException();
            if(kitReady(asset))return localKit(asset);
            JSONObject item=publications.optJSONObject(asset);
            javax.net.ssl.HttpsURLConnection req=(javax.net.ssl.HttpsURLConnection)new java.net.URL(item.optString("url")).openConnection();
            req.setConnectTimeout(18000);req.setReadTimeout(35000);req.setUseCaches(false);
            req.setRequestProperty("Accept","application/pdf");
            req.setInstanceFollowRedirects(false);
            try{
                if(req.getResponseCode()!=200)throw new IOException("No disponible");
                try(InputStream in=req.getInputStream()){return storePublication(asset,in);}
            }finally{req.disconnect();}
        }
    }
    File storePublication(String asset,InputStream input) throws IOException {
        synchronized(KantuActivity.class){
            if(!remote(asset)||input==null)throw new IOException();
            JSONObject item=publications.optJSONObject(asset);
            long size=item.optLong("size");
            if(getFilesDir().getUsableSpace()<size+16000000L)throw new IOException("Sin espacio");
            File target=localKit(asset),stage=new File(getFilesDir(),"kit-temporal.part");
            try{
                java.security.MessageDigest hash=java.security.MessageDigest.getInstance("SHA-256");
                try(FileOutputStream out=new FileOutputStream(stage)){
                    byte[] block=new byte[65536];long used=0,last=0;int n;
                    while((n=input.read(block))!=-1){
                        used+=n;
                        if(used>size||!alive())throw new IOException("Se canceló la descarga");
                        out.write(block,0,n);hash.update(block,0,n);
                        if(used-last>262144){kitProgress((int)(100*used/size));last=used;}
                    }
                    out.flush();
                    if(used!=size)throw new IOException("Archivo distinto");
                }
                StringBuilder stamp=new StringBuilder();
                for(byte b:hash.digest())stamp.append(String.format(java.util.Locale.US,"%02x",b&255));
                if(!item.optString("sha256").equals(stamp.toString()))throw new IOException("La edición cambió");
                if(!stage.renameTo(target))throw new IOException("No se pudo guardar");
                return target;
            }catch(java.security.NoSuchAlgorithmException e){throw new IOException(e);}
            finally{stage.delete();}
        }
    }
    String officialLink(String asset){
        JSONObject item=publications.optJSONObject(asset);
        return item==null?"":item.optString("browser",item.optString("url"));
    }
    void kitProgress(int percent){}
    boolean allowed(String s) {
        return remote(s) || s!=null && s.matches("(?:libros|literatura|fichas|cuadernos|videos|atlas|laminas|archivo)/[A-Za-z0-9_-]{1,82}\\.(?:pdf|mp4|png|jpg)");
    }
    // El afiche conserva su tamaño al abrir el selector de Android. En el
    // estado de la actividad solo se guarda el nombre de un archivo privado.
    private File temporalDeAfiche(String nombre){
        if(nombre==null||!nombre.matches("afiche-[0-9a-f-]{36}\\.png"))return null;
        return new File(getCacheDir(),nombre);
    }
    void prepararAfiche(String datos){
        if(datos==null||datos.length()>2000000||!datos.startsWith("iVBORw0KGgo"))return;
        final File archivo=temporalDeAfiche("afiche-"+java.util.UUID.randomUUID()+".png");
        if(archivo==null)return;
        try {
            byte[] contenido=android.util.Base64.decode(datos,android.util.Base64.DEFAULT);
            BitmapFactory.Options medida=new BitmapFactory.Options();
            medida.inJustDecodeBounds=true;
            BitmapFactory.decodeByteArray(contenido,0,contenido.length,medida);
            if(medida.outWidth!=1200||medida.outHeight!=1500||!"image/png".equals(medida.outMimeType)){
                toast("No se pudo preparar el afiche.");return;
            }
            try(FileOutputStream salida=new FileOutputStream(archivo)){salida.write(contenido);}
            runOnUiThread(()->{
                if(!alive()||exportAsset!=null||exportText!=null){archivo.delete();return;}
                save(archivo.getName(),null,"Mi afiche de Kantu",".png","image/png");
                if(exportAsset==null)archivo.delete();
            });
        }catch(Exception fallo){archivo.delete();toast("No se pudo preparar el afiche. Revisa el espacio disponible.");}
    }
    void saveAsset(String name,String title){
        if(!allowed(name))return;
        if(remote(name)&&!kitReady(name)){toast("Espera a que termine la descarga del PDF.");return;}
        String ext=name.substring(name.lastIndexOf('.'));
        String type=ext.equals(".pdf")?"application/pdf":ext.equals(".mp4")?"video/mp4":ext.equals(".png")?"image/png":"image/jpeg";
        save(name,null,title,ext,type);
    }
    void save(String asset,String text,String title,String ext,String type){
        if(exportAsset!=null||exportText!=null)return;
        String safe=title.replaceAll("[^0-9a-zA-ZáéíóúÁÉÍÓÚñÑüÜ ._-]"," ").trim();
        if(safe.isEmpty())safe="Kantu";
        if(safe.length()>80)safe=safe.substring(0,80);
        exportAsset=asset;exportText=text;drawing=text!=null&&("image/png".equals(type)||"application/pdf".equals(type));
        Intent file=new Intent(Intent.ACTION_CREATE_DOCUMENT).setType(type)
            .addCategory(Intent.CATEGORY_OPENABLE).putExtra(Intent.EXTRA_TITLE,safe+ext);
        try {startActivityForResult(file,SAVE_FILE);}
        catch(Exception e){exportAsset=null;exportText=null;toast("No se encontró un administrador de archivos.");}
    }
    @Override public void onSaveInstanceState(Bundle out){
        super.onSaveInstanceState(out);
        out.putBoolean("drawing",drawing);
        if(exportAsset!=null)out.putString("asset",exportAsset);
        if(exportText!=null&&exportText.length()<120000)out.putString("text",exportText);
    }
    @Override public void onActivityResult(int request,int result,Intent data) {
        super.onActivityResult(request,result,data);
        if(request!=SAVE_FILE)return;
        final String path=exportAsset, text=exportText;
        final boolean encoded=drawing;drawing=false;
        exportAsset=exportText=null;
        final File temporal=temporalDeAfiche(path);
        if(result!=RESULT_OK||data==null||data.getData()==null){if(temporal!=null)temporal.delete();return;}
        Uri uri=data.getData();
        if(!ContentResolver.SCHEME_CONTENT.equals(uri.getScheme())){if(temporal!=null)temporal.delete();toast("Selecciona una carpeta del dispositivo.");return;}
        io.execute(()->{
            try(InputStream in=temporal!=null?new FileInputStream(temporal):path==null?new ByteArrayInputStream(encoded?android.util.Base64.decode(text,android.util.Base64.DEFAULT):text.getBytes(StandardCharsets.UTF_8)):remote(path)?new FileInputStream(localKit(path)):getAssets().open(path);
                OutputStream out=getContentResolver().openOutputStream(uri,"w")) {
                if(out==null)throw new IOException();
                transfer(in,out);
                toast("Copia guardada");
            }catch(Exception e){toast("No se pudo guardar. Revisa el espacio disponible.");}
            finally{if(temporal!=null)temporal.delete();}
        });
    }
    static void transfer(InputStream input,OutputStream output) throws IOException{
        byte[] buf=new byte[65536]; int got;
        while((got=input.read(buf))!=-1)output.write(buf,0,got);
        output.flush();
    }
    // PdfRenderer necesita un descriptor cuyo inicio coincida con el del documento.
    File readCache(String asset) throws IOException {
        if(!allowed(asset))throw new IOException();
        if(remote(asset))return kit(asset);
        File f=new File(getCacheDir(),"lectura-"+asset.replace('/','-'));
        for(File old:getCacheDir().listFiles())if(old.getName().startsWith("lectura-")&&!old.equals(f))old.delete();
        long timestamp=new File(getApplicationInfo().sourceDir).lastModified();
        if(f.exists()&&f.length()>0&&f.lastModified()>=timestamp)return f;
        File t=new File(getCacheDir(),f.getName()+".part");
        try(InputStream in=getAssets().open(asset,AssetManager.ACCESS_STREAMING);OutputStream out=new FileOutputStream(t)) { transfer(in,out); }
        if(!t.renameTo(f))throw new IOException("No se pudo preparar el recurso");
        return f;
    }
    @Override protected void onDestroy(){io.shutdown();super.onDestroy();}
}
