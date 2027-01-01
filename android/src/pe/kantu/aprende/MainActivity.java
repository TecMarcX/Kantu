package pe.kantu.aprende;

import android.app.*;
import android.content.*;
import android.content.res.*;
import android.graphics.Color;
import android.os.*;
import android.net.Uri;
import android.media.AudioAttributes;
import android.media.MediaPlayer;
import android.view.*;
import android.webkit.*;
import android.widget.*;
import android.speech.tts.*;
import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;
import org.json.JSONObject;

public final class MainActivity extends KantuActivity {
    private static final String HOST="appassets.androidplatform.net";
    private static final String INDEX="https://"+HOST+"/index.html";
    private static final Map<String,String> MIME=new HashMap<>();
    static {
        String[] types={"js","application/javascript","css","text/css","html","text/html","ttf","font/ttf",
                "woff2","font/woff2","svg","image/svg+xml","png","image/png","jpg","image/jpeg","webp","image/webp",
                "json","application/json","txt","text/plain","vtt","text/vtt"};
        for(int i=0;i<types.length;i+=2)MIME.put(types[i],types[i+1]);
    }
    WebView browser;
    TextToSpeech tts;
    boolean readyVoice,initializing,foreground;
    String pendingRead;
    String readLang="es";
    private int ritmoLectura=100;
    private MediaPlayer locucion;
    int readId=0;
    boolean released=false;

    private static WebResourceResponse reject(){
        return new WebResourceResponse("text/plain","UTF-8",404,"Not Found",Collections.emptyMap(),new ByteArrayInputStream(new byte[0]));
    }
    private WebResourceResponse local(Uri u){
        if(!"https".equals(u.getScheme())||!HOST.equals(u.getHost())||u.getPort()!=-1)return reject();
        String name=u.getPath();
        if(name==null||!name.matches("/[a-zA-Z0-9_-]+(?:/[a-zA-Z0-9_-]+)*\\.[a-z0-9]+"))return reject();
        if(name.startsWith("/hoja/")||name.startsWith("/muestra/")){
            try{return Folio.mostrar(this,name);}catch(IOException e){return reject();}
        }
        String ext=name.substring(name.lastIndexOf('.')+1);
        String type=MIME.get(ext);
        if(type==null)return reject();
        try{
            InputStream body=getAssets().open(name.substring(1),AssetManager.ACCESS_STREAMING);
            Map<String,String> headers=new HashMap<>();
            headers.put("X-Content-Type-Options","nosniff");headers.put("Cache-Control","no-store");
            if(ext.equals("html"))headers.put("Content-Security-Policy","default-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; script-src 'self'; connect-src 'none'; frame-src 'none'; object-src 'none'; base-uri 'none'; form-action 'none'");
            return new WebResourceResponse(type,type.startsWith("font/")||type.startsWith("image/")?null:"UTF-8",200,"OK",headers,body);
        }catch(IOException e){return reject();}
    }
    private View portada;
    @Override public void onCreate(Bundle state){
        super.onCreate(state);
        abrirBiblioteca();
    }
    // El tema muestra la insignia mientras se inicializa WebView antes de tomar el foco.
    private void abrirBiblioteca(){
        frame.removeAllViews();
        LinearLayout panel=new LinearLayout(this);
        panel.setBackgroundColor(dark?NIGHT:PAPER);
        panel.setOrientation(LinearLayout.VERTICAL);
        panel.setGravity(Gravity.CENTER);
        panel.setClickable(true);
        ImageView insignia=new ImageView(this);
        insignia.setImageResource(R.drawable.ic_logo);
        android.graphics.drawable.GradientDrawable fondo=new android.graphics.drawable.GradientDrawable();
        fondo.setColor(0xff067969);fondo.setCornerRadius(dp(25));insignia.setBackground(fondo);
        panel.addView(insignia,new LinearLayout.LayoutParams(dp(88),dp(88)));
        TextView nombre=label("Kantu Perú",24,true);
        nombre.setGravity(Gravity.CENTER);nombre.setPadding(0,dp(15),0,dp(5));panel.addView(nombre);
        TextView mensaje=label("Abriendo tu biblioteca…",15,false);mensaje.setGravity(Gravity.CENTER);panel.addView(mensaje);
        portada=panel;
        frame.addView(panel,new FrameLayout.LayoutParams(-1,-1));
        if(alive() && browser==null)createView();
    }
    private void mostrarContenido(WebView lector){
        if(!alive()||browser!=lector||portada==null)return;
        final View panel=portada;
        lector.postVisualStateCallback(1,new WebView.VisualStateCallback(){
            @Override public void onComplete(long id){
                if(!alive()||browser!=lector||portada!=panel)return;
                frame.removeView(panel);portada=null;
                lector.setImportantForAccessibility(View.IMPORTANT_FOR_ACCESSIBILITY_AUTO);
                reportFullyDrawn();
            }
        });
    }
    @SuppressWarnings("deprecation")
    void createView(){
        if (!alive())return;
        try{
            browser=new WebView(this);
        }catch(Throwable e){
            unavailable("Para abrir la biblioteca, instala o actualiza Android System WebView en tu teléfono.");
            return;
        }
        WebSettings cfg=browser.getSettings();
        cfg.setJavaScriptEnabled(true);cfg.setDomStorageEnabled(true);
        cfg.setAllowContentAccess(false);cfg.setAllowFileAccess(false);
        cfg.setAllowFileAccessFromFileURLs(false);cfg.setAllowUniversalAccessFromFileURLs(false);
        cfg.setJavaScriptCanOpenWindowsAutomatically(false);cfg.setBlockNetworkLoads(true);
        cfg.setMixedContentMode(WebSettings.MIXED_CONTENT_NEVER_ALLOW);
        cfg.setCacheMode(WebSettings.LOAD_NO_CACHE);
        cfg.setSupportMultipleWindows(false);cfg.setBuiltInZoomControls(true);cfg.setDisplayZoomControls(false);
        cfg.setTextZoom(100);
        if(Build.VERSION.SDK_INT>=29)cfg.setForceDark(WebSettings.FORCE_DARK_OFF);
        browser.setBackgroundColor(dark?NIGHT:PAPER);
        browser.setWebViewClient(new WebViewClient() {
            @Override public WebResourceResponse shouldInterceptRequest(WebView view,WebResourceRequest r){
                return "GET".equals(r.getMethod())?local(r.getUrl()):reject();
            }
            @Override public boolean shouldOverrideUrlLoading(WebView view,WebResourceRequest r){
                if(r.isForMainFrame()&&r.hasGesture())openWeb(r.getUrl());
                return true;
            }
            @Override public void onPageFinished(WebView vista,String direccion){
                if(INDEX.equals(direccion)&&vista==browser&&portada!=null){
                    vista.evaluateJavascript("!!(document.querySelector('#nav button') && window.backKantu)",resultado->{
                        if(!alive()||vista!=browser||portada==null)return;
                        if("true".equals(resultado))mostrarContenido(vista);
                        else unavailable("No se pudo cargar el inicio de Kantu. Puedes volver a intentarlo sin perder tu avance.");
                    });
                }
            }
            @Override public void onReceivedError(WebView view,WebResourceRequest r,WebResourceError error){
                if(r.isForMainFrame())unavailable("No se pudo abrir Kantu. Vuelve a intentarlo.");
            }
            @Override public boolean onRenderProcessGone(WebView view,RenderProcessGoneDetail detail){
                if(browser==view){frame.removeView(view);browser=null;view.destroy();unavailable("Android pausó la lectura. Puedes volver a tu último tema.");}
                return true;
            }
        });
        browser.setWebChromeClient(new WebChromeClient(){
            @Override public boolean onConsoleMessage(ConsoleMessage c){
                if(c.messageLevel()==ConsoleMessage.MessageLevel.ERROR)android.util.Log.e("Kantu","Interfaz, línea "+c.lineNumber()+" "+c.message());
                return true;
            }
        });
        browser.addJavascriptInterface(new Bridge(),"Kantu");
        browser.setImportantForAccessibility(View.IMPORTANT_FOR_ACCESSIBILITY_NO_HIDE_DESCENDANTS);
        frame.addView(browser,0,new FrameLayout.LayoutParams(-1,-1));
        browser.loadUrl(INDEX);
    }
    void unavailable(String message){
        if(!alive())return;
        LinearLayout box=new LinearLayout(this);box.setOrientation(LinearLayout.VERTICAL);box.setGravity(Gravity.CENTER);
        box.setPadding(dp(28),dp(28),dp(28),dp(28));
        box.addView(label(message,17,false));
        box.addView(command("Reintentar","Reintentar",v->{releaseView();abrirBiblioteca();}));
        portada=null;frame.removeAllViews();frame.addView(box);
    }
    private void openWeb(Uri u){
        if(u==null||!"https".equals(u.getScheme())||u.getHost()==null||HOST.equals(u.getHost())||u.getUserInfo()!=null)return;
        try {startActivity(new Intent(Intent.ACTION_VIEW,u).addCategory(Intent.CATEGORY_BROWSABLE));}
        catch(Exception e){toast("Abre el enlace con un navegador instalado.");}
    }
    private void script(String js){if(browser!=null&&alive())browser.evaluateJavascript(js,null);}
    final class Bridge {
        @JavascriptInterface public String pack(String path){
            if(path==null||!path.matches("packs/[ps][0-9]{4,6}\\.json"))return "";
            try(InputStream stream=getAssets().open(path);ByteArrayOutputStream body=new ByteArrayOutputStream()){
                transfer(stream,body);
                return body.toString("UTF-8");
            }catch(IOException e){return "";}
        }
        @JavascriptInterface public String storage(){return storageInfo();}
        @JavascriptInterface public boolean removePack(String ref){return removeDocument(ref);}
        @JavascriptInterface public boolean hasPack(String path){return kitReady(path);}
        @JavascriptInterface public void night(boolean chosen) {
            runOnUiThread(()->{systemTheme(chosen);getSharedPreferences("reader",0).edit().putBoolean("night",chosen).apply();});
        }
        @JavascriptInterface public void open(String url) {if(url!=null&&url.length()<=4096)runOnUiThread(()->openWeb(Uri.parse(url)));}
        @JavascriptInterface public void copy(String text){
            if(text==null||text.length()>40000)return;
            runOnUiThread(()->{ClipboardManager cb=(ClipboardManager)getSystemService(CLIPBOARD_SERVICE);
                if(cb!=null)cb.setPrimaryClip(ClipData.newPlainText("Kantu Perú",text));});
        }
        @JavascriptInterface public void pdf(String path,String title,int page,String index) {
            if(!allowed(path)||!path.endsWith(".pdf")||title==null||title.length()>256||index==null||index.length()>175000)return;
            runOnUiThread(()->startActivity(new Intent(MainActivity.this,ReaderActivity.class)
                .putExtra("path",path).putExtra("title",title).putExtra("page",page).putExtra("toc",index)));
        }
        @JavascriptInterface public void importPDF(String path,String title,int page,String index){
            if(!remote(path)||title==null||title.length()>256||index==null||index.length()>175000)return;
            runOnUiThread(()->startActivity(new Intent(MainActivity.this,ReaderActivity.class)
              .putExtra("path",path).putExtra("title",title).putExtra("page",page).putExtra("toc",index).putExtra("import",true)));
        }
        @JavascriptInterface public int position(String path) {
            return allowed(path)?getSharedPreferences("reader",0).getInt(path,0):0;
        }
        @JavascriptInterface public void play(String path,String title){
            if(!allowed(path)||!path.endsWith(".mp4")||title==null||title.length()>256)return;
            runOnUiThread(()->startActivity(new Intent(MainActivity.this,PlayerActivity.class)
                .putExtra("path",path).putExtra("title",title)));
        }
        @JavascriptInterface public void saveFile(String path,String title){
            if(!allowed(path)||title==null||title.length()>256)return;
            runOnUiThread(()->saveAsset(path,title));
        }
        @JavascriptInterface public void informe(String pdf){
            if(pdf==null||pdf.length()>116000||!pdf.startsWith("JVBERi0"))return;
            runOnUiThread(()->save(null,pdf,"Mi avance en Kantu",".pdf","application/pdf"));
        }
        @JavascriptInterface public void afiche(String png){
            prepararAfiche(png);
        }
        @JavascriptInterface public void art(String png){
            if(png==null||png.length()>116000||!png.startsWith("iVBORw0KGgo"))return;
            runOnUiThread(()->save(null,png,"Mi diseño de Kantu",".png","image/png"));
        }
        @JavascriptInterface public void notes(String text){
            if(text!=null&&text.length()<=1200000)runOnUiThread(()->save(null,text,"Mis apuntes de Kantu",".txt","text/plain"));
        }
        @JavascriptInterface public void ritmo(int porcentaje){
            if(porcentaje==75||porcentaje==100||porcentaje==125)runOnUiThread(()->ritmoLectura=porcentaje);
        }
        @JavascriptInterface public void read(String text){
            if(text!=null&&text.length()<=45000)runOnUiThread(()->{if(foreground){stopVoice();readLang="es";requestRead(text);}});
        }
        @JavascriptInterface public void english(String text){
            if(text!=null&&text.length()<=1000)runOnUiThread(()->{if(foreground){stopVoice();readLang="en";requestRead(text);}});
        }
        @JavascriptInterface public void fraseEnIngles(String nombre,String texto){
            if(nombre==null||!nombre.matches("[0-9a-f]{20}")||texto==null||texto.isEmpty()||texto.length()>1000)return;
            runOnUiThread(()->{
                if(!foreground||!alive())return;
                stopVoice();
                readLang="en";
                reproducirLocucion("voces",new String[]{nombre},0,texto);
            });
        }
        @JavascriptInterface public void vozCastellana(String codigos,String texto){
            if(codigos==null||codigos.length()>629||!codigos.matches("[0-9a-f]{20}(,[0-9a-f]{20}){0,29}"))return;
            if(texto==null||texto.isEmpty()||texto.length()>5000)return;
            runOnUiThread(()->{
                if(!foreground||!alive())return;
                stopVoice();
                readLang="es";
                reproducirLocucion("escucha",codigos.split(","),0,texto);
            });
        }
        @JavascriptInterface public void stop(){runOnUiThread(()->stopVoice());}
    }
    // El nombre identifica un audio cerrado del catálogo. No se interpretan URL.
    private void soltarLocucion(){
        MediaPlayer anterior=locucion;
        locucion=null;
        if(anterior!=null)anterior.release();
    }
    private void usarVozInstalada(MediaPlayer intento,String texto){
        if(intento!=locucion)return;
        soltarLocucion();
        script("if(window.onVoice)onVoice(false)");
        if(foreground&&alive())requestRead(texto);
    }
    private void reproducirLocucion(String carpeta,String[] nombres,int indice,String texto){
        MediaPlayer pieza=new MediaPlayer();
        locucion=pieza;
        try(AssetFileDescriptor archivo=getAssets().openFd(carpeta+"/"+nombres[indice]+".ogg")){
            pieza.setAudioAttributes(new AudioAttributes.Builder()
                    .setContentType(AudioAttributes.CONTENT_TYPE_SPEECH)
                    .setUsage(AudioAttributes.USAGE_MEDIA).build());
            pieza.setDataSource(archivo.getFileDescriptor(),archivo.getStartOffset(),archivo.getLength());
            pieza.setOnPreparedListener(lista->{
                if(lista!=locucion||!foreground||!alive())return;
                try{
                    if(ritmoLectura!=100)lista.setPlaybackParams(
                            lista.getPlaybackParams().setSpeed(ritmoLectura/100f).setPitch(1f));
                    lista.start();
                }catch(RuntimeException error){usarVozInstalada(lista,texto);}
            });
            pieza.setOnCompletionListener(fin->{
                if(fin!=locucion)return;
                soltarLocucion();
                if(indice+1<nombres.length&&foreground&&alive()){
                    reproducirLocucion(carpeta,nombres,indice+1,texto);
                }else{
                    script("if(window.onVoice)onVoice(false)");
                }
            });
            pieza.setOnErrorListener((intento,codigo,detalle)->{
                usarVozInstalada(intento,texto);
                return true;
            });
            if(indice==0)script("if(window.onVoice)onVoice(true)");
            pieza.prepareAsync();
        }catch(IOException|RuntimeException error){usarVozInstalada(pieza,texto);}
    }
    private void stopVoice(){
        pendingRead=null;readId++;
        soltarLocucion();
        if(tts!=null&&readyVoice)tts.stop();
        script("if(window.onVoice)onVoice(false)");
    }
    private void requestRead(String text){
        if(tts!=null&&readyVoice){say(text);return;}
        pendingRead=text;
        if(initializing)return;
        initializing=true;
        tts=new TextToSpeech(getApplicationContext(),status->runOnUiThread(()->{
            initializing=false;
            if(tts==null||!alive())return;
            if(status==TextToSpeech.SUCCESS){
                {
                    readyVoice=true;
                    tts.setOnUtteranceProgressListener(new UtteranceProgressListener(){
                        @Override public void onStart(String id){}
                        @Override public void onDone(String id){finishRead(id,false);}
                        @Override public void onError(String id){finishRead(id,true);}
                    });
                    if(pendingRead!=null&&foreground)say(pendingRead);
                    pendingRead=null;return;
                }
            }
            boolean habiaLectura=pendingRead!=null;
            pendingRead=null;tts.shutdown();tts=null;
            if(habiaLectura)toast("Activa una voz sin conexión en los ajustes de lectura de Android.");
        }));
    }
    private void finishRead(String id,boolean error){
        runOnUiThread(()->{if(id!=null&&id.equals("fin"+readId)){
            script("if(window.onVoice)onVoice(false)");
            if(error)toast("No se pudo leer. Revisa la voz del dispositivo.");
        }});
    }
    private void say(String text){
        Set<Voice> voices=tts.getVoices();
        Voice best=null;int score=-1000;
        boolean english="en".equals(readLang);
        if(voices!=null)for(Voice voice:voices){
            Locale locale=voice.getLocale();
            if(!readLang.equals(locale.getLanguage())||voice.isNetworkConnectionRequired())continue;
            if(voice.getFeatures()!=null&&voice.getFeatures().contains(TextToSpeech.Engine.KEY_FEATURE_NOT_INSTALLED))continue;
            int rank=(locale.getCountry().equals(english?"US":"PE")?1200:locale.getCountry().equals(english?"GB":"MX")?600:0)+voice.getQuality();
            if(rank>score){score=rank;best=voice;}
        }
        if(best==null||tts.setVoice(best)!=TextToSpeech.SUCCESS){
            toast("Instala una voz sin conexión en "+(english?"inglés":"español")+" en los ajustes de lectura de Android.");
            return;
        }
        tts.setSpeechRate((english?.82f:.94f)*ritmoLectura/100f);
        script("if(window.onVoice)onVoice(true)");
        int limit=Math.min(3000,TextToSpeech.getMaxSpeechInputLength()-10);
        while(text.length()>limit){
            int cut=text.lastIndexOf(' ',limit);if(cut<1)cut=limit;
            tts.speak(text.substring(0,cut),TextToSpeech.QUEUE_ADD,null,"parte"+readId);
            text=text.substring(cut).trim();
        }
        if(tts.speak(text,TextToSpeech.QUEUE_ADD,null,"fin"+readId)==TextToSpeech.ERROR)finishRead("fin"+readId,true);
    }
    @SuppressWarnings("deprecation")
    @Override public void onBackPressed(){
        if(browser==null||browser.getParent()==null){finish();return;}
        browser.evaluateJavascript("window.backKantu ? window.backKantu() : false",value->{
            if(!"true".equals(value)&&alive())finish();
        });
    }
    @Override public void onResume(){
        super.onResume();foreground=true;
        if(browser!=null){browser.onResume();script("if(window.wakeKantu)wakeKantu()");}
    }
    @Override public void onPause(){
        foreground=false;stopVoice();if(browser!=null)browser.onPause();super.onPause();
    }
    private void releaseView(){
        if(browser!=null){frame.removeView(browser);browser.removeJavascriptInterface("Kantu");browser.destroy();browser=null;}
    }
    @Override public void onDestroy(){
        soltarLocucion();
        if(tts!=null){tts.stop();tts.shutdown();tts=null;}
        releaseView();super.onDestroy();
    }
}
