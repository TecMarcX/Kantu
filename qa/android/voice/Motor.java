package pe.kantu.audiotest;
import java.util.*;
import android.speech.tts.*;
import android.media.AudioFormat;
import android.util.Log;
/** Solo emulador. Devuelve bloques silenciosos de 9.2 s para medir si una frase pasa de escena. */
public class Motor extends TextToSpeechService {
    volatile boolean stopped=false;
    public int onIsLanguageAvailable(String language,String country,String variant) {
        if("spa".equals(language)||"eng".equals(language))return TextToSpeech.LANG_COUNTRY_AVAILABLE;
        return TextToSpeech.LANG_NOT_SUPPORTED;
    }
    public String[] onGetLanguage(){return new String[]{"spa","PER",""};}
    public int onLoadLanguage(String language,String country,String variant) {
        return onIsLanguageAvailable(language,country,variant);
    }
    public List<Voice> onGetVoices(){
        List<Voice> result=new ArrayList<>();
        result.add(new Voice("es-PE",new Locale("es","PE"),Voice.QUALITY_NORMAL,Voice.LATENCY_NORMAL,false,Collections.emptySet()));
        result.add(new Voice("en-US",Locale.US,Voice.QUALITY_NORMAL,Voice.LATENCY_NORMAL,false,Collections.emptySet()));
        return result;
    }
    public String onGetDefaultVoiceNameFor(String lang,String country,String variant){return "eng".equals(lang)?"en-US":"es-PE";}
    public int onLoadVoice(String voice){return TextToSpeech.SUCCESS;}
    public int onIsValidVoiceName(String voice){return TextToSpeech.SUCCESS;}
    public void onStop(){stopped=true;Log.i("KantuTest","STOP");}
    public void onSynthesizeText(SynthesisRequest req,SynthesisCallback cb) {
        stopped=false;
        Log.i("KantuTest","START "+req.getVoiceName()+" l="+req.getCharSequenceText().length());
        if(cb.start(16000,AudioFormat.ENCODING_PCM_16BIT,1)!=TextToSpeech.SUCCESS)return;
        byte[] buffer=new byte[Math.min(4096,cb.getMaxBufferSize())];
        for(int n=0;n<294400&&!stopped;n+=buffer.length) {
            if(cb.audioAvailable(buffer,0,Math.min(buffer.length,294400-n))!=TextToSpeech.SUCCESS)return;
        }
        if(!stopped){cb.done();Log.i("KantuTest","SENT");}
    }
}
