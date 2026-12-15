# DIVA Android security assessment

Where does sensitive input go after a user submits it? In this group assignment, we traced test data through Android logs, preference writes and SQLite queries in Damn Insecure and Vulnerable App (DIVA), an intentionally vulnerable training app.

**My contribution** was demonstrating the logging issue and contributing to the group report. The storage and input validation findings are group results.

## Method

We used a rooted Genymotion Android emulator on Windows 11. We compared DIVA’s on-screen behavior with ADB Logcat and Frida observations in Runtime Mobile Security (RMS). The scripts are intended for DIVA with disposable test data.

## Findings

| Task and script | What we observed | Risk and recommended fix |
| --- | --- | --- |
| 6 · [Logging](scripts/diva_log_monitor.js) | The test card number appeared in an error log. | Anyone with log access could read it. Log an error code and omit the submitted value. |
| 7 · [Storage](scripts/diva_sharedprefs_monitor.js) | The preference write included a readable username and password. | Saving passwords puts credentials at risk. Avoid retaining passwords and use short-lived session tokens. |
| 8 · [Input validation](scripts/diva_sql_monitor.js) | A lookup intended for one user returned multiple records. | A user could see other accounts’ data. Bind query parameters and enforce access checks. |

## Assignment screenshots

<details open>
<summary>Logging · DIVA input and the corresponding RMS message</summary>

![DIVA checkout input alongside the same value in the RMS error log](screenshots/logging.png)

</details>

<details>
<summary>Storage · SharedPreferences write</summary>

![RMS showing the lab credentials passed to the preferences editor](screenshots/preferences.jpg)

This captures the values at write time. It does not establish how they were stored on disk.

</details>

<details>
<summary>Input validation · SQLite monitor source</summary>

![Figure 13 showing the SQLite monitor in the script editor](screenshots/sqlite.png)

Figure 13 shows the script. The group report documents the returned records separately in Figure 14.

</details>

The logging and storage scripts come from pages 9 and 11 of the assignment. The SQLite script was transcribed from Figure 13 on page 12.
