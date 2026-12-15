Java.perform(function () {
    try {
        var Editor = Java.use(
            "android.app.SharedPreferencesImpl$EditorImpl"
        );

        var putString = Editor.putString.overload(
            "java.lang.String",
            "java.lang.String"
        );

        putString.implementation = function (key, value) {
            send("[SharedPreferences] Key: " + key);
            send("[SharedPreferences] Value: " + value);

            return putString.call(this, key, value);
        };

        send("[+] SharedPreferences monitor installed");
    } catch (error) {
        send("[-] SharedPreferences hook error: " + error);
    }
});
