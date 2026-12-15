# Android security assessment | ICT 6109

**Saima Siddique Tashfia · IICT, BUET · Ethical Hacking · Group Assignment 01**

The assessment examined how DIVA, an Android training app, handled test data in logs, local preferences and database queries. The course report documents runtime observations with Logcat, Frida and RMS. The examples here turn those observations into repeatable checks using synthetic data.

**Contribution and scope.** Saima demonstrated the logging issue and contributed to the group report. The report also covers storage and input handling. The Java, JavaScript and Python examples in this repository are AI-assisted follow-up work. They run on a desktop and have not been tested inside a modified DIVA build.

## Evidence and code

| Report location | Recorded observation | Follow-up implementation |
|---|---|---|
| Tasks 5–6, pp. 6–10 | A value entered into the app appeared in diagnostic output. Page 9 contains the logging monitor script. | [Java event logger](SafeDiagnostics.java) accepts fixed event codes. [JavaScript checker](audit-events.js) rejects output outside the allowed format. |
| Task 7, pp. 10–12 | The team observed readable credentials during a preferences write. Page 11 contains the storage script. | [Storage tests](test_controls.py) use a temporary SQLite store to check field selection, export contents and sign-out. |
| Task 8, pp. 12–13 | A lookup returned multiple records where a single match was expected. Figure 13 shows the input-validation script. | [Query tests](test_controls.py) check bound parameters, exact matches, apostrophes, Unicode and rejected updates. |

## Run the examples

Use Python 3.10+, a JDK 17+ with source-file support and Node.js 18+. No package installation, Android device, network access or private data is needed once those runtimes are installed.

```sh
python verify.py
```

The runner executes five database tests, generates six Java events and passes them to the JavaScript checker. Four separate checker tests include malformed records. [Recorded output](verification.txt) shows six accepted events and zero rejected events for the Java example. To run only the database checks, use `python test_controls.py`.

## Match a private copy of the assignment

```sh
python verify_report.py "path/to/original-report.pdf"
```

The [verifier](verify_report.py) compares the PDF with [SHA-256 fingerprints](report-fingerprints.json). If Poppler's pdftotext is installed, it also checks the first text script blocks on pages 9 and 11 after removing whitespace. The page 12 script appears as a figure and has no text fingerprint. A re-export may change the file hash. A match identifies the same source material and does not establish authorship or execution on its own.

Keep the report outside the repository. The source contains identifying information and lab screenshots. No raw traces, device-wide monitoring code or certificate bypass scripts are distributed here.

## Limits

The tests demonstrate possible controls. They do not confirm a fix on Android. A follow-up Android review would need release-build evidence for logging, preferences and lookup behavior. The SQLite example checks logical data handling only. It does not simulate Android storage encryption or secure erasure.
