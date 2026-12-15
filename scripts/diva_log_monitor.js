Java.perform(function () {
    var Log = Java.use("android.util.Log");

    var logError = Log.e.overload(
        "java.lang.String",
        "java.lang.String"
    );

    logError.implementation = function (tag, message) {
        send("[DIVA Log.e] Tag: " + tag);
        send("[DIVA Log.e] Message: " + message);

        return logError.call(this, tag, message);
    };

    send("[+] DIVA logging monitor installed");
});
