import java.awt.image.BufferedImage;
import java.io.File;
import javax.imageio.ImageIO;

/** Isolated JVM smoke test for the JRE's JPEG ImageIO reader and writer. */
public final class ImageIOProbe {
    public static void main(String[] args) throws Exception {
        File jpeg = File.createTempFile("sagetv-imageio-", ".jpg");
        try {
            BufferedImage source = new BufferedImage(8, 8, BufferedImage.TYPE_INT_RGB);
            source.setRGB(4, 4, 0x00ff00);
            if (!ImageIO.write(source, "jpeg", jpeg)) {
                throw new IllegalStateException("No JPEG ImageIO writer");
            }
            if (!ImageIO.getImageReadersByFormatName("jpeg").hasNext()) {
                throw new IllegalStateException("No JPEG ImageIO reader");
            }
            BufferedImage decoded = ImageIO.read(jpeg);
            if (decoded == null || decoded.getWidth() != 8 || decoded.getHeight() != 8) {
                throw new IllegalStateException("JPEG decode returned wrong image");
            }
            System.out.println("JPEG ImageIO write/read passed");
        } finally {
            jpeg.delete();
        }
    }
}
