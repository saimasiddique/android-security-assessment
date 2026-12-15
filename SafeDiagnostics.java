import java.util.ArrayList;
import java.util.List;
import java.util.function.Consumer;

/**
 * Android-independent logging boundary. A caller may supply an Android log sink.
 * The public API accepts event codes only. No form field reaches the sink.
 */
public final class SafeDiagnostics {
    enum Event { FORM_ACCEPTED, FORM_REJECTED, SIGNED_OUT }
    private final Consumer<String> sink;

    SafeDiagnostics(Consumer<String> sink) { this.sink = sink; }

    void record(Event event) { sink.accept("account:" + event.name()); }

    // Exercise the same diagnostic path for synthetic success and failure cases.
    void submit(String value) {
        record(value == null || value.isBlank() || value.length() > 48
               ? Event.FORM_REJECTED : Event.FORM_ACCEPTED);
    }

    public static void main(String[] args) {
        var lines = new ArrayList<String>();
        var audit = new SafeDiagnostics(lines::add);
        String marker = "SYNTHETIC-PRIVATE-MARKER";
        audit.submit(marker);
        audit.submit(marker.repeat(5));
        audit.submit(null);
        audit.submit("  ");
        audit.submit(marker + "\naccount:SIGNED_OUT");
        audit.record(Event.SIGNED_OUT);
        var expected = List.of("account:FORM_ACCEPTED", "account:FORM_REJECTED",
            "account:FORM_REJECTED", "account:FORM_REJECTED",
            "account:FORM_ACCEPTED", "account:SIGNED_OUT");
        if (!lines.equals(expected) || lines.stream().anyMatch(x -> x.contains(marker)))
            throw new AssertionError("Unexpected diagnostic output");
        lines.forEach(System.out::println);
    }
}
