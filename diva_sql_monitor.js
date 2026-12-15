Java.perform(function () {
    try {
        var SQLiteDatabase =
            Java.use("android.database.sqlite.SQLiteDatabase");

        var rawQuery = SQLiteDatabase.rawQuery.overload(
            "java.lang.String",
            "[Ljava.lang.String;"
        );

        rawQuery.implementation = function (sql, selectionArgs) {
            send("========== SQLite rawQuery ==========");
            send("SQL: " + sql);

            if (selectionArgs !== null) {
                send("Arguments: " + selectionArgs);
            } else {
                send("Arguments: null");
            }

            send("=====================================");

            return rawQuery.call(this, sql, selectionArgs);
        };

        send("[+] RMS SQLite rawQuery monitor installed");
    } catch (error) {
        send("[-] SQLite monitor error: " + error);
    }
});
