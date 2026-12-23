import java.io.File;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.LinkedHashMap;
import java.util.Map;

import org.crosswire.jsword.book.Book;
import org.crosswire.jsword.book.Books;
import org.crosswire.jsword.book.sword.SwordBookPath;
import org.crosswire.jsword.passage.Key;
import org.crosswire.jsword.versification.BibleBook;
import org.crosswire.jsword.versification.Versification;
import org.crosswire.jsword.versification.system.Versifications;

/**
 * Reads modules as a JSword front end does, for tests/test_jsword.py.
 * Arguments: a SWORD directory and a file of tab-separated commands:
 *   lookup MODULE KEY  -> prints "lookup MODULE KEY TEXT" (TEXT "!error ..." on failure)
 *   verse MODULE REF   -> prints "verse MODULE REF ok|bad", REF an osisRef
 *                         checked against the module's Versification
 */
public class JSwordCheck {
    public static void main(String[] args) throws Exception {
        SwordBookPath.setAugmentPath(new File[] { new File(args[0]) });
        Map<String, Versification> v11n = new LinkedHashMap<>();
        StringBuilder out = new StringBuilder();
        for (String line : Files.readAllLines(Paths.get(args[1]), StandardCharsets.UTF_8)) {
            String[] c = line.split("\t");
            Book book = Books.installed().getBook(c[1]);
            String result;
            if (book == null) {
                result = "!error module not loaded";
            } else if (c[0].equals("lookup")) {
                try {
                    Key key = book.getKey(c[2]);
                    result = book.getRawText(key);
                } catch (Throwable e) {
                    result = "!error " + e;
                }
            } else {
                if (!v11n.containsKey(c[1])) {
                    String name = book.getBookMetaData().getProperty("Versification");
                    v11n.put(c[1], name == null ? null : Versifications.instance().getVersification(name));
                }
                result = valid(v11n.get(c[1]), c[2]) ? "ok" : "bad";
            }
            out.append(line).append('\t').append(result.replace('\n', ' ').replace('\t', ' ')).append('\n');
        }
        System.out.write(out.toString().getBytes(StandardCharsets.UTF_8));
        System.out.flush();
    }

    private static boolean valid(Versification v, String ref) {
        if (v == null) {
            return false;
        }
        for (String part : ref.split("-")) {
            String[] p = part.split("\\.");
            BibleBook book = BibleBook.fromOSIS(p[0]);
            if (book == null || !v.containsBook(book)) {
                return false;
            }
            int chapter = Integer.parseInt(p[1]);
            if (chapter > v.getLastChapter(book)) {
                return false;
            }
            if (p.length > 2 && Integer.parseInt(p[2]) > v.getLastVerse(book, chapter)) {
                return false;
            }
        }
        return true;
    }
}
