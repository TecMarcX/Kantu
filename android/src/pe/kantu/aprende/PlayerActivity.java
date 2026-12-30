package pe.kantu.aprende;

import android.content.res.AssetFileDescriptor;
import android.content.res.Configuration;
import android.graphics.Color;
import android.media.*;
import android.os.*;
import android.view.*;
import android.widget.*;
import java.util.Locale;

public final class PlayerActivity extends KantuActivity {
    private final Handler clock=new Handler(Looper.getMainLooper());
    private MediaPlayer player;
    private Narrador narrator;
    private boolean seeking;
    private String path;
    private TextView play, time, speed, info;
    private LinearLayout header, controls;
    private FrameLayout stage;
    private SurfaceView screen;
    private SeekBar slider;
    private boolean aliveSurface,prepared,dragging,done,wantsPlay=true,active,cinema=false;
    private int last=0;
    private float rate=1;
    private final Runnable update=new Runnable(){
        public void run(){
            if(prepared&&active){
                if(!dragging&&!seeking){
                    if(wantsPlay&&!done&&aliveSurface)narrator.tick(player.getCurrentPosition(),player.getDuration(),rate);
                    syncTime();
                }
                clock.postDelayed(this,narrator.on()?120:350);
            }
        }
    };
    @Override public void onCreate(Bundle state){
        super.onCreate(state);
        path=getIntent().getStringExtra("path");
        if(!allowed(path)||!path.endsWith(".mp4")){finish();return;}
        systemTheme(true);
        last=getSharedPreferences("reader",0).getInt(path,0);
        LinearLayout main=new LinearLayout(this);main.setOrientation(LinearLayout.VERTICAL);main.setBackgroundColor(NIGHT);
        header=topBar(getIntent().getStringExtra("title"),path);
        narrator=new Narrador(this,path);
        header.addView(narrator.button(),2);
        main.addView(header,new LinearLayout.LayoutParams(-1,-2));
        stage=new FrameLayout(this);stage.setBackgroundColor(Color.BLACK);
        main.addView(stage,new LinearLayout.LayoutParams(-1,0,1f));
        screen=new SurfaceView(this);
        stage.addView(screen,new FrameLayout.LayoutParams(-1,-1,Gravity.CENTER));
        info=label("Abriendo video…",16,false);info.setGravity(Gravity.CENTER);
        info.setPadding(dp(16),0,dp(16),0);stage.addView(info);
        stage.setContentDescription("Mostrar u ocultar controles de reproducción");
        stage.setOnClickListener(v->cinema(!cinema));
        stage.addOnLayoutChangeListener((v,l,t,r,b,l0,t0,r0,b0)->{if(r-l!=r0-l0||b-t!=b0-t0)resize();});
        slider=new SeekBar(this);slider.setContentDescription("Posición del video");
        slider.setMinimumHeight(dp(48));slider.setProgressTintList(android.content.res.ColorStateList.valueOf(0xff7ce4c8));
        slider.setThumbTintList(android.content.res.ColorStateList.valueOf(0xffd4fbee));
        slider.setOnSeekBarChangeListener(new SeekBar.OnSeekBarChangeListener(){
            public void onProgressChanged(SeekBar s,int n,boolean user){if(user&&prepared){time.setText(duration(n)+" / "+duration(player.getDuration()));if(!dragging)seek(n);}}
            public void onStartTrackingTouch(SeekBar s){dragging=true;narrator.reset();if(prepared&&player.isPlaying())player.pause();}
            public void onStopTrackingTouch(SeekBar s){dragging=false;seek(s.getProgress());}
        });
        main.addView(slider,new LinearLayout.LayoutParams(-1,-2));
        controls=bar();
        play=command("Pausa","Pausar video",v->{if(prepared){if(wantsPlay&&!done){wantsPlay=false;narrator.reset();if(player.isPlaying())player.pause();}else{wantsPlay=true;if(done)seek(0);startIfReady();}syncTime();}});
        controls.addView(play);controls.addView(command("−5 s","Retroceder cinco segundos",v->{if(prepared)seek(player.getCurrentPosition()-5000);}));
        time=label("0:00",14,true);time.setGravity(Gravity.CENTER);
        controls.addView(time,new LinearLayout.LayoutParams(0,-2,1f));
        controls.addView(command("+5 s","Adelantar cinco segundos",v->{if(prepared)seek(player.getCurrentPosition()+5000);}));
        speed=command("1×","Cambiar velocidad",v->{
            if(!prepared)return;
            rate=rate==1?1.25f:rate==1.25f?1.5f:rate==1.5f?.75f:1f;
            try{boolean playing=player.isPlaying();player.setPlaybackParams(player.getPlaybackParams().setSpeed(rate));if(!playing)player.pause();
                speed.setText((rate==1?"1":String.valueOf(rate).replace('.',','))+"×");}
            catch(Exception e){toast("El dispositivo no permite cambiar la velocidad.");}
        });controls.addView(speed);
        main.addView(controls,new LinearLayout.LayoutParams(-1,-2));
        frame.addView(main);
        screen.getHolder().addCallback(new SurfaceHolder.Callback(){
            public void surfaceChanged(SurfaceHolder h,int f,int w,int y){}
            public void surfaceCreated(SurfaceHolder h){
                aliveSurface=true;
                if(player!=null){player.setDisplay(h);startIfReady();return;}
                player=new MediaPlayer();
                try(AssetFileDescriptor fd=getAssets().openFd(path)){
                    player.setDataSource(fd.getFileDescriptor(),fd.getStartOffset(),fd.getLength());
                    player.setDisplay(h);
                    player.setOnPreparedListener(mp->{
                        prepared=true;info.setVisibility(View.GONE);resize();
                        slider.setMax(mp.getDuration());if(last>0&&last<mp.getDuration()-1300)seek(last);
                        startIfReady();syncTime();clock.removeCallbacks(update);clock.post(update);
                    });
                    player.setOnSeekCompleteListener(mp->{seeking=false;startIfReady();syncTime();});
                    player.setOnErrorListener((mp,what,extra)->{showError();return true;});
                    player.setOnCompletionListener(mp->{done=true;wantsPlay=false;narrator.ended();cinema(false);syncTime();savePosition();});
                    player.prepareAsync();
                }catch(Exception ex){showError();}
            }
            public void surfaceDestroyed(SurfaceHolder h){
                aliveSurface=false;narrator.reset();
                if(player!=null){if(prepared&&player.isPlaying())player.pause();player.setDisplay(null);}
            }
        });
    }
    private void cinema(boolean hidden) {
        cinema=hidden;
        header.setVisibility(hidden?View.GONE:View.VISIBLE);slider.setVisibility(hidden?View.GONE:View.VISIBLE);
        controls.setVisibility(hidden?View.GONE:View.VISIBLE);
    }
    private void showError(){
        prepared=false;clock.removeCallbacks(update);narrator.reset();info.setText("No se pudo reproducir aquí. Usa el botón de descarga para abrir el video en otro reproductor.");
        info.setVisibility(View.VISIBLE);cinema(false);
    }
    private void seek(int n){
        if(!prepared)return;
        done=false;seeking=true;narrator.reset();if(player.isPlaying())player.pause();
        player.seekTo(Math.max(0,Math.min(player.getDuration()-1,n)),MediaPlayer.SEEK_CLOSEST);
    }
    private void resize(){
        if(!prepared||stage.getWidth()==0||stage.getHeight()==0)return;
        int w=player.getVideoWidth(),h=player.getVideoHeight();
        if(w<1||h<1)return;
        float ratio=Math.min((float)stage.getWidth()/w,(float)stage.getHeight()/h);
        screen.setLayoutParams(new FrameLayout.LayoutParams(Math.round(w*ratio),Math.round(h*ratio),Gravity.CENTER));
    }
    void voiceUpdated(){
        if(!active||!prepared)return;
        if(narrator.holds()){if(player.isPlaying())player.pause();}
        else startIfReady();
        syncTime();
    }
    private void startIfReady(){
        if(active&&aliveSurface&&prepared&&wantsPlay&&!done&&!dragging&&!seeking&&!narrator.holds()&&!player.isPlaying()){player.start();screen.setKeepScreenOn(true);}
    }
    private String duration(int t){return String.format(Locale.ROOT,"%d:%02d",t/60000,(t/1000)%60);}
    private void syncTime(){
        if(!prepared)return;
        play.setText(done?"Repetir":wantsPlay?"Pausa":"Ver");
        play.setContentDescription(done?"Repetir video":wantsPlay?"Pausar video":"Reproducir video");
        screen.setKeepScreenOn(wantsPlay&&!done&&active);
        int n=done?player.getDuration():player.getCurrentPosition();slider.setProgress(n);
        time.setText(duration(n)+" / "+duration(player.getDuration()));
    }
    private void savePosition(){
        if(prepared)getSharedPreferences("reader",0).edit().putInt(path,done?0:player.getCurrentPosition()).apply();
    }
    @Override protected void onResume(){super.onResume();active=true;startIfReady();clock.removeCallbacks(update);clock.post(update);}
    @Override protected void onPause(){
        active=false;clock.removeCallbacks(update);if(narrator!=null)narrator.reset();
        if(prepared){if(player.isPlaying())player.pause();savePosition();}
        super.onPause();
    }
    @Override protected void onDestroy(){
        clock.removeCallbacks(update);prepared=false;if(narrator!=null)narrator.dispose();
        if(player!=null){player.release();player=null;}super.onDestroy();
    }
}
