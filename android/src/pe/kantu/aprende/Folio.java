package pe.kantu.aprende;
import android.os.ParcelFileDescriptor;
import android.graphics.*;
import android.graphics.pdf.PdfRenderer;
import android.webkit.WebResourceResponse;
import java.io.*;
import java.util.*;
import java.util.regex.*;

/** Lee solo una página de un PDF ya verificado y guardado por el estudiante. */
final class Folio {
    private static final Pattern EXAMEN=Pattern.compile("/hoja/([A-Za-z0-9_-]{1,60})/([0-9]{1,4})\\.png");
    private static final Pattern LAMINA=Pattern.compile("/muestra/((?:estante|bed)/[A-Za-z0-9_-]{1,60})/([0-9]{1,4})\\.png");
    static synchronized WebResourceResponse mostrar(KantuActivity actividad,String ruta) throws IOException {
        boolean vistaPrevia=ruta.startsWith("/muestra/");
        Matcher partes=(vistaPrevia?LAMINA:EXAMEN).matcher(ruta);
        if(!partes.matches())throw new IOException();
        String recurso=(vistaPrevia?"":"estante/")+partes.group(1)+".pdf";
        if(!actividad.kitReady(recurso))throw new IOException();
        int indice=Integer.parseInt(partes.group(2))-1;
        try(ParcelFileDescriptor descriptor=ParcelFileDescriptor.open(actividad.localKit(recurso),ParcelFileDescriptor.MODE_READ_ONLY);
            PdfRenderer documento=new PdfRenderer(descriptor)){
            if(indice<0||indice>=documento.getPageCount())throw new IOException();
            try(PdfRenderer.Page pagina=documento.openPage(indice)){
                if(pagina.getHeight()<1||pagina.getWidth()<1)throw new IOException();
                float proporcion=(float)pagina.getHeight()/pagina.getWidth();
                int ancho=vistaPrevia?Math.min(960,Math.round(1344/proporcion)):1344;
                int alto=Math.round(proporcion*ancho);
                if(ancho<1||alto<1||alto>2496)throw new IOException();
                Bitmap imagen=Bitmap.createBitmap(ancho,alto,Bitmap.Config.ARGB_8888);
                try{
                    imagen.eraseColor(Color.WHITE);
                    pagina.render(imagen,null,null,PdfRenderer.Page.RENDER_MODE_FOR_DISPLAY);
                    ByteArrayOutputStream memoria=new ByteArrayOutputStream(200000);
                    if(!imagen.compress(Bitmap.CompressFormat.PNG,100,memoria))throw new IOException();
                    Map<String,String> cabeceras=new HashMap<>();
                    cabeceras.put("X-Content-Type-Options","nosniff");
                    cabeceras.put("Cache-Control","no-store");
                    return new WebResourceResponse("image/png",null,200,"OK",cabeceras,new ByteArrayInputStream(memoria.toByteArray()));
                }finally{imagen.recycle();}
            }
        }catch(RuntimeException|OutOfMemoryError error){throw new IOException(error);}
    }
}
