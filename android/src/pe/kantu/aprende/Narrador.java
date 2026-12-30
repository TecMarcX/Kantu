package pe.kantu.aprende;

import android.os.Handler;
import android.os.Looper;
import android.speech.tts.TextToSpeech;
import android.speech.tts.UtteranceProgressListener;
import android.speech.tts.Voice;
import android.widget.TextView;
import java.io.*;
import java.util.*;
import org.json.JSONArray;

/** Sigue las escenas del video con una voz local de Android. No sube datos de audio. */
final class Narrador {
    private final PlayerActivity parent;
    private final TextView control;
    private final Handler handler=new Handler(Looper.getMainLooper());
    private TextToSpeech engine;
    private final ArrayList<String> lines=new ArrayList<>();
    private boolean enabled,loading,reading,pausedForText,closed;
    private int current=-1,seq,session;
    private final Runnable watchdog=()->{if(reading||loading)fail();};
    Narrador(PlayerActivity parent,String path){
        this.parent=parent;
        control=parent.command("Voz","Activar narración sin conexión",v->toggle());
        try(InputStream in=parent.getAssets().open(path+".json");ByteArrayOutputStream buf=new ByteArrayOutputStream()){
            byte[] bytes=new byte[4096];int count;
            while((count=in.read(bytes))>0)buf.write(bytes,0,count);
            JSONArray data=new JSONArray(buf.toString("UTF-8"));
            for(int i=0;i<data.length();i++)lines.add(data.getString(i));
        }catch(Exception e){lines.clear();}
        if(lines.isEmpty())control.setVisibility(android.view.View.GONE);
    }
    TextView button(){return control;}
    boolean holds(){return pausedForText||loading;}
    boolean on(){return enabled;}
    private void label(){
        control.setText(!enabled?"Voz":loading?"Voz…":"Voz ✓");
        control.setContentDescription(enabled?"Desactivar narración":"Activar narración sin conexión");
    }
    private void toggle(){
        if(closed)return;
        if(enabled){stop();parent.voiceUpdated();return;}
        enabled=true;loading=true;label();parent.voiceUpdated();
        int request=++session;
        handler.postDelayed(watchdog,13000);
        try{
            engine=new TextToSpeech(parent.getApplicationContext(),status->handler.post(()->selectVoice(request,status)));
        }catch(RuntimeException error){fail();}
    }
    private void selectVoice(int request,int status){
        if(!enabled||closed||request!=session)return;
        handler.removeCallbacks(watchdog);
        if(status!=TextToSpeech.SUCCESS||engine==null){fail();return;}
        try{
            Voice best=null;int score=-1;
            Set<Voice> list=engine.getVoices();
            if(list!=null)for(Voice voice:list){
                Locale language=voice.getLocale();
                if(voice.isNetworkConnectionRequired()||!"es".equals(language.getLanguage()))continue;
                Set<String> features=voice.getFeatures();
                if(features!=null&&features.contains(TextToSpeech.Engine.KEY_FEATURE_NOT_INSTALLED))continue;
                int value=("PE".equals(language.getCountry())?1200:"MX".equals(language.getCountry())?600:0)+voice.getQuality();
                if(value>score){best=voice;score=value;}
            }
            if(best==null||engine.setVoice(best)!=TextToSpeech.SUCCESS){fail();return;}
            engine.setSpeechRate(.94f);
            engine.setOnUtteranceProgressListener(new UtteranceProgressListener(){
                public void onStart(String id){}
                public void onDone(String id){handler.post(()->complete(id,false));}
                public void onError(String id){handler.post(()->complete(id,true));}
            });
            loading=false;label();parent.voiceUpdated();
        }catch(RuntimeException ex){fail();}
    }
    private void complete(String id,boolean error){
        if(closed||!enabled||!reading||!String.valueOf(seq).equals(id))return;
        reading=false;pausedForText=false;handler.removeCallbacks(watchdog);
        if(error)fail();else parent.voiceUpdated();
    }
    void tick(int millis,int duration,float rate){
        if(!enabled||loading||closed||engine==null||duration<=0||lines.isEmpty())return;
        int step=Math.max(1,duration/lines.size());
        int i=Math.max(0,Math.min(lines.size()-1,millis/step));
        // Algunos reproductores publican una posición 0 antes de notificar el fin.
        // Un salto explícito restablece current a -1.
        if(i<current)return;
        // Una entrega tardía del reloj (por ejemplo en un teléfono lento)
        // no debe interrumpir la frase anterior al ingresar en la siguiente.
        if(reading&&i>current){
            if(!pausedForText){pausedForText=true;parent.voiceUpdated();}
            return;
        }
        if(i!=current){
            if(current>=0)i=Math.min(i,current+1);
            current=i;reading=true;pausedForText=false;
            int token=++seq;
            try{
                if(engine.speak(lines.get(i),TextToSpeech.QUEUE_FLUSH,null,String.valueOf(token))==TextToSpeech.ERROR){fail();return;}
            }catch(RuntimeException err){fail();return;}
            handler.removeCallbacks(watchdog);handler.postDelayed(watchdog,35000);
        }
        if(reading&&millis>=(i+1)*step-(int)(800*rate)&&!pausedForText){pausedForText=true;parent.voiceUpdated();}
    }
    void ended(){
        // Al agotarse la pista se puede estar pronunciando la última frase.
        // Una nueva reproducción, un salto o salir sí la cancelarán.
        if(!reading||current!=lines.size()-1)reset();
        else pausedForText=false;
    }
    void reset(){
        ++seq;current=-1;pausedForText=false;reading=false;
        if(!loading)handler.removeCallbacks(watchdog);
        if(engine!=null&&!loading)try{engine.stop();}catch(RuntimeException ignored){}
    }
    private void fail(){
        if(closed)return;
        stop();
        parent.toast("Activa una voz sin conexión en español en los ajustes de Android. El video sigue con texto.");
        parent.voiceUpdated();
    }
    private void stop(){
        ++session;loading=false;enabled=false;reset();label();
        if(engine!=null)try{engine.shutdown();}catch(RuntimeException ignored){}
        engine=null;
    }
    void dispose(){closed=true;stop();handler.removeCallbacksAndMessages(null);}
}
