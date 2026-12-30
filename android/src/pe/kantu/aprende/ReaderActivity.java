package pe.kantu.aprende;

import android.app.AlertDialog;
import android.content.*;
import android.graphics.*;
import android.graphics.pdf.PdfRenderer;
import android.os.*;
import android.view.*;
import android.widget.*;
import android.text.*;
import java.util.*;
import org.json.*;
import android.net.Uri;
import java.io.InputStream;

public final class ReaderActivity extends KantuActivity {
    private PdfRenderer pdf;
    private String path,title;
    private int first;
    private static final int CHOOSE_PDF=181;
    private boolean fromFile;
    private ScrollView alternatives;
    private TextView message;
    private LinearLayout bottom;
    private final ArrayList<Entry> chapters=new ArrayList<>();
    private int count,page;
    private volatile int generation;
    private TextView pageInfo,prev,next,index,flip,progressText;
    private ProgressBar loading;
    private Paper paper;
    private int qualityWidth;
    private static final class Entry{
        String label,search;
        int page;boolean paired;
        Entry(String label,int page){this.label=label;this.page=page;this.search=normalized(label);}
        public String toString(){return label+"   ·   pág. "+page;}
    }
    static String normalized(String text){
        return java.text.Normalizer.normalize(text.toLowerCase(Locale.ROOT),java.text.Normalizer.Form.NFD).replaceAll("\\p{M}","");
    }
    @Override public void onCreate(Bundle state){
        super.onCreate(state);
        path=getIntent().getStringExtra("path");title=getIntent().getStringExtra("title");
        if(!allowed(path)||!path.endsWith(".pdf")){finish();return;}
        LinearLayout main=new LinearLayout(this);main.setOrientation(LinearLayout.VERTICAL);
        main.addView(topBar(title,path),new LinearLayout.LayoutParams(-1,-2));
        FrameLayout stage=new FrameLayout(this);
        paper=new Paper();
        stage.addView(paper,new FrameLayout.LayoutParams(-1,-1));
        loading=new ProgressBar(this);
        stage.addView(loading,new FrameLayout.LayoutParams(dp(44),dp(44),Gravity.CENTER));
        main.addView(stage,new LinearLayout.LayoutParams(-1,0,1f));
        bottom=bar();bottom.setGravity(Gravity.CENTER);
        index=command("Índice","Índice de contenidos",v->showIndex());
        prev=command("‹","Página anterior",v->go(page-1));
        prev.setTextSize(32);
        pageInfo=command("…","Ir a la página",v->choosePage());
        next=command("›","Página siguiente",v->go(page+1));
        next.setTextSize(32);
        TextView zoom=command("+","Ampliar o restablecer página",v->paper.toggle());
        zoom.setTextSize(26);
        TextView zoomOut=command("−","Reducir página",v->paper.reduce());
        zoomOut.setTextSize(24);
        try {
            JSONArray table=new JSONArray(getIntent().getStringExtra("toc"));
            for(int n=0;n<table.length();n++){
                JSONArray t=table.getJSONArray(n);
                Entry entry=new Entry((t.getInt(0)>1?"    ":"")+t.getString(1),t.getInt(2));
                entry.paired=remote(path)&&t.optInt(3,0)==entry.page+1;
                chapters.add(entry);
            }
        }catch(Exception ignored){}
        if(chapters.isEmpty())index.setVisibility(View.GONE);
        bottom.addView(index);bottom.addView(prev);
        bottom.addView(pageInfo,new LinearLayout.LayoutParams(0,-2,1f));bottom.addView(next);
        if(getResources().getConfiguration().screenWidthDp>=360)bottom.addView(zoomOut);
        bottom.addView(zoom);
        main.addView(bottom,new LinearLayout.LayoutParams(-1,-2));
        if(remote(path)){
            flip=command("Ver reverso","Ver reverso",v->{int side=otherSide(page);if(side>0)go(side);});
            flip.setVisibility(View.GONE);
            main.addView(flip,1,new LinearLayout.LayoutParams(-1,dp(48)));
            progressText=label(kitReady(path)?"Preparando el documento…":"Descargando el PDF original…",15,true);
            progressText.setGravity(Gravity.CENTER);
            FrameLayout.LayoutParams labelBox=new FrameLayout.LayoutParams(-1,-2,Gravity.CENTER);labelBox.topMargin=dp(65);
            stage.addView(progressText,labelBox);
            alternatives=new ScrollView(this);alternatives.setFillViewport(true);
            alternatives.setBackgroundColor(surface());
            LinearLayout options=new LinearLayout(this);options.setOrientation(LinearLayout.VERTICAL);
            options.setPadding(dp(30),dp(18),dp(30),dp(18));options.setGravity(Gravity.CENTER);
            message=label("",17,true);message.setGravity(Gravity.CENTER);message.setPadding(0,0,0,dp(16));
            TextView help=label("Si ya tienes el PDF original, puedes elegirlo en tu teléfono. Se revisará que coincida con la edición de la biblioteca.",15,false);
            help.setGravity(Gravity.CENTER);help.setPadding(0,0,0,dp(20));
            options.addView(message);options.addView(help);
            options.addView(command("Elegir el PDF original","Elegir el PDF original del dispositivo",v->selectFile()));
            options.addView(command("Abrir la fuente","Abrir el PDF en el navegador",v->{
                try{startActivity(new Intent(Intent.ACTION_VIEW,Uri.parse(officialLink(path))));}
                catch(Exception e){toast("No se encontró un navegador instalado.");}
            }));
            options.addView(command("Volver a intentar","Volver a intentar la descarga",v->loadPdf(null)));
            alternatives.addView(options,new ScrollView.LayoutParams(-1,-2));
            stage.addView(alternatives,new FrameLayout.LayoutParams(-1,-1));
            alternatives.setVisibility(View.GONE);
        }
        frame.addView(main);
        int request=getIntent().getIntExtra("page",0);
        int last=getSharedPreferences("reader",0).getInt(path,1);
        first=state!=null?state.getInt("position",1):request>0?request:last;
        if(remote(path)&&(getIntent().getBooleanExtra("import",false)||state!=null&&state.getBoolean("selecting"))&&!kitReady(path)){
            offerFile("Abre tu copia del material.");
            if(state==null)selectFile();
        }else loadPdf(null);
    }
    void selectFile(){
        Intent pick=new Intent(Intent.ACTION_OPEN_DOCUMENT).addCategory(Intent.CATEGORY_OPENABLE).setType("application/pdf");
        try{startActivityForResult(pick,CHOOSE_PDF);}
        catch(Exception e){toast("No se encontró un administrador de archivos.");}
    }
    @Override public void onActivityResult(int code,int result,Intent data){
        super.onActivityResult(code,result,data);
        if(code!=CHOOSE_PDF||result!=RESULT_OK||data==null||!remote(path))return;
        Uri uri=data.getData();
        if(uri!=null&&ContentResolver.SCHEME_CONTENT.equals(uri.getScheme()))loadPdf(uri);
    }
    void offerFile(String text){
        if(!alive()||alternatives==null)return;
        bottom.setVisibility(View.GONE);loading.setVisibility(View.GONE);
        alternatives.setVisibility(View.VISIBLE);message.setText(text);
    }
    void loadPdf(Uri uri){
        fromFile=uri!=null;
        if(alternatives!=null)alternatives.setVisibility(View.GONE);
        bottom.setVisibility(View.VISIBLE);
        loading.setVisibility(View.VISIBLE);
        if(progressText!=null)progressText.setText(fromFile?"Comprobando el documento…":kitReady(path)?"Preparando el documento…":"Descargando el PDF original…");
        io.execute(()->{
            try{
                if(uri!=null){
                    try(InputStream in=getContentResolver().openInputStream(uri)){ storePublication(path,in); }
                }
                ParcelFileDescriptor fd=ParcelFileDescriptor.open(readCache(path),ParcelFileDescriptor.MODE_READ_ONLY);
                try{pdf=new PdfRenderer(fd);}catch(Exception ex){fd.close();throw ex;}
                int total=pdf.getPageCount();
                runOnUiThread(()->{if(alive()){count=total;go(Math.min(Math.max(1,first),count));}});
            }catch(Throwable e){
                runOnUiThread(()->{
                    if(remote(path))offerFile(fromFile?"No se pudo verificar este archivo. Elige el PDF completo de la fuente.":"No se pudo descargar el PDF.");
                    else error("No se pudo preparar el PDF. Libera algo de espacio y vuelve a intentarlo.");
                });
            }
        });
    }
    @Override void kitProgress(int percent){
        runOnUiThread(()->{if(alive()&&progressText!=null)progressText.setText((fromFile?"Comprobando el documento · ":"Descargando el PDF original · ")+percent+" %");});
    }
    void error(String msg){if(alive()){loading.setVisibility(View.GONE);if(progressText!=null&&progressText.getVisibility()==View.VISIBLE)progressText.setText(msg);else toast(msg);}}
    int otherSide(int dest){
        if(flip==null)return 0;
        for(Entry entry:chapters){
            if(!entry.paired)continue;
            if(entry.page==dest)return dest+1;
            if(entry.page+1==dest)return dest-1;
        }
        return 0;
    }
    void go(int dest){
        if(dest<1||dest>count)return;
        if(flip!=null){
            int side=otherSide(dest);
            flip.setVisibility(side>0&&side<=count?View.VISIBLE:View.GONE);
            flip.setText(side<dest?"Ver frente":"Ver reverso");
            flip.setContentDescription(flip.getText());progressText.setVisibility(View.GONE);
        }
        page=dest;qualityWidth=0;paper.reset();
        paper.setContentDescription(title+", página "+page+" de "+count);
        pageInfo.setText(page+" / "+count);pageInfo.setContentDescription("Página "+page+" de "+count+". Ir a otra página");
        prev.setEnabled(page>1);next.setEnabled(page<count);
        next.setAlpha(next.isEnabled()?1f:.32f);prev.setAlpha(prev.isEnabled()?1f:.32f);
        getSharedPreferences("reader",0).edit().putInt(path,page).apply();
        requestRender();
    }
    void requestRender(){
        if(page<1||!alive()||paper.getWidth()==0)return;
        int need=Math.min(2450,(int)(Math.max(paper.getWidth(),660)*Math.max(1.32f,paper.zoom)));
        if(need<=qualityWidth)return;
        qualityWidth=need;
        int token=++generation,which=page-1;
        if(paper.bitmap==null)loading.setVisibility(View.VISIBLE);
        io.execute(()->{
            if(token!=generation||pdf==null)return;
            try(PdfRenderer.Page p=pdf.openPage(which)){
                float ratio=p.getHeight()/(float)p.getWidth();
                int width=(int)Math.min(need, Math.sqrt(4500000f/ratio));
                Bitmap bmp=Bitmap.createBitmap(width,Math.max(1,Math.round(width*ratio)),Bitmap.Config.ARGB_8888);
                bmp.eraseColor(Color.WHITE);
                p.render(bmp,null,null,PdfRenderer.Page.RENDER_MODE_FOR_DISPLAY);
                runOnUiThread(()->{
                    if(token!=generation||!alive()){bmp.recycle();return;}
                    loading.setVisibility(View.GONE);
                    paper.bitmap=bmp;paper.bounds();paper.invalidate();
                });
            }catch(Throwable e){runOnUiThread(()->{if(token==generation){qualityWidth=0;error("No se pudo dibujar la página. Prueba con otra página o guarda una copia.");}});}
        });
    }
    void showIndex(){
        if(count<1)return;
        LinearLayout box=new LinearLayout(this);box.setOrientation(LinearLayout.VERTICAL);box.setPadding(dp(16),dp(8),dp(16),dp(8));
        EditText search=new EditText(this);search.setHint("Buscar en el índice");search.setSingleLine();box.addView(search);
        ListView list=new ListView(this);
        final ArrayList<Entry> shown=new ArrayList<>(chapters);
        ArrayAdapter<Entry> adapter=new ArrayAdapter<>(this,android.R.layout.simple_list_item_1,shown);
        list.setAdapter(adapter);
        box.addView(list,new LinearLayout.LayoutParams(-1,0,1));
        AlertDialog dialog=new AlertDialog.Builder(this).setTitle("Índice").setView(box).setNegativeButton("Cerrar",null).create();
        search.addTextChangedListener(new TextWatcher(){
            public void beforeTextChanged(CharSequence s,int p,int a,int b){}
            public void onTextChanged(CharSequence s,int p,int a,int b){}
            public void afterTextChanged(Editable e){
                String key=normalized(e.toString().trim());shown.clear();
                for(Entry ent:chapters)if(ent.search.contains(key))shown.add(ent);
                adapter.notifyDataSetChanged();list.setSelection(0);
            }
        });
        list.setOnItemClickListener((p,v,pos,id)->{go(shown.get(pos).page);dialog.dismiss();});
        dialog.show();
        dialog.getWindow().setLayout(-1,(int)(getResources().getDisplayMetrics().heightPixels*.8f));
        int focus=0;
        for(int i=0;i<shown.size();i++)if(shown.get(i).page<=page)focus=i;
        list.setSelection(focus);
    }
    void choosePage(){
        if(count==0)return;
        EditText field=new EditText(this);field.setInputType(InputType.TYPE_CLASS_NUMBER);
        field.setHint("Página del PDF");field.setText(String.valueOf(page));field.selectAll();
        FrameLayout box=new FrameLayout(this);box.setPadding(dp(24),dp(8),dp(24),0);box.addView(field);
        AlertDialog dialog=new AlertDialog.Builder(this).setTitle("Elige una página de 1 a "+count).setView(box).setPositiveButton("Ir",null).setNegativeButton("Cancelar",null).show();
        dialog.getButton(AlertDialog.BUTTON_POSITIVE).setOnClickListener(v->{
            int number=0;
            try{number=Integer.parseInt(field.getText().toString());}catch(Exception ignored){}
            if(number>=1&&number<=count){go(number);dialog.dismiss();}
            else field.setError("Escribe un número de 1 a "+count);
        });
        field.setOnEditorActionListener((v,id,ev)->{dialog.getButton(AlertDialog.BUTTON_POSITIVE).performClick();return true;});
    }
    @Override public void onSaveInstanceState(Bundle out){super.onSaveInstanceState(out);out.putInt("position",page>0?page:first);out.putBoolean("selecting",alternatives!=null&&alternatives.getVisibility()==View.VISIBLE);}
    @Override protected void onDestroy(){generation++;io.execute(()->{if(pdf!=null)pdf.close();});super.onDestroy();}
    final class Paper extends View{
        Bitmap bitmap;float zoom=1,dx,dy;
        Paint paint=new Paint(Paint.FILTER_BITMAP_FLAG|Paint.ANTI_ALIAS_FLAG);
        final RectF area=new RectF();
        boolean scaled;
        final GestureDetector gestures;
        final ScaleGestureDetector scale;
        Paper(){
            super(ReaderActivity.this);
            setBackgroundColor(dark?0xff202d30:0xffe4edea);
            scale=new ScaleGestureDetector(getContext(),new ScaleGestureDetector.SimpleOnScaleGestureListener(){
                public boolean onScaleBegin(ScaleGestureDetector s){scaled=true;return true;}
                public boolean onScale(ScaleGestureDetector s){resize(zoom*s.getScaleFactor(),s.getFocusX(),s.getFocusY());return true;}
                public void onScaleEnd(ScaleGestureDetector s){requestRender();}
            });
            gestures=new GestureDetector(getContext(),new GestureDetector.SimpleOnGestureListener(){
                public boolean onDown(MotionEvent e){scaled=false;return true;}
                public boolean onDoubleTap(MotionEvent e){scaled=true;resize(zoom>1.2?1:2.25f,e.getX(),e.getY());requestRender();return true;}
                public boolean onScroll(MotionEvent e1,MotionEvent e2,float x,float y){
                    if(!scale.isInProgress()){dx-=x;dy-=y;bounds();invalidate();}return true;
                }
                public boolean onFling(MotionEvent e1,MotionEvent e2,float vx,float vy){
                    if(zoom==1&&!scaled&&e1!=null&&Math.abs(vx)>dp(480)&&Math.abs(vx)>2*Math.abs(vy)&&Math.abs(e2.getX()-e1.getX())>dp(36)){
                        go(page+(vx<0?1:-1));return true;
                    }
                    return false;
                }
            });
        }
        void toggle(){resize(zoom>=3.9?1:zoom*1.55f,getWidth()/2f,getHeight()/2f);requestRender();}
        void reduce(){resize(zoom/1.55f,getWidth()/2f,getHeight()/2f);}
        void resize(float target,float fx,float fy){
            float previous=zoom;zoom=Math.min(4,Math.max(1,target));
            dx=fx-(fx-dx)*zoom/previous;dy=fy-(fy-dy)*zoom/previous;
            bounds();invalidate();
        }
        void bounds(){
            if(bitmap==null)return;
            float width=getWidth()*zoom,height=width*bitmap.getHeight()/bitmap.getWidth();
            dx=width<=getWidth()?(getWidth()-width)*.5f:Math.max(getWidth()-width,Math.min(dx,0));
            dy=height<=getHeight()?(getHeight()-height)*.5f:Math.max(getHeight()-height,Math.min(dy,0));
            area.set(dx,dy,dx+width,dy+height);
        }
        void reset(){zoom=1;dx=dy=0;bitmap=null;invalidate();}
        @Override public boolean onTouchEvent(MotionEvent event){
            scale.onTouchEvent(event);gestures.onTouchEvent(event);return true;
        }
        @Override protected void onSizeChanged(int w,int h,int oldw,int oldh){bounds();requestRender();}
        @Override protected void onDraw(Canvas canvas){if(bitmap!=null)canvas.drawBitmap(bitmap,null,area,paint);}
    }
}
