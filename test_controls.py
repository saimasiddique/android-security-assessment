"""Tasks 7 and 8: defensive controls on a disposable SQLite database."""
import sqlite3
import unittest

class Preferences:
    def __init__(self, db):
        self.db = db
        db.execute("CREATE TABLE prefs (name TEXT PRIMARY KEY, theme TEXT NOT NULL)")

    def save(self, form):
        # Explicit projection prevents newly added form fields being persisted.
        name, theme = form["name"], form["theme"]
        if not isinstance(name, str) or not 1 <= len(name.strip()) <= 48:
            raise ValueError("invalid display name")
        if theme not in ("light", "dark"):
            raise ValueError("invalid theme")
        with self.db:
            self.db.execute("INSERT OR REPLACE INTO prefs VALUES (?, ?)", (name, theme))

    def lookup(self, name):
        return self.db.execute("SELECT theme FROM prefs WHERE name = ?", (name,)).fetchall()

    def sign_out(self, name):
        with self.db:
            self.db.execute("DELETE FROM prefs WHERE name = ?", (name,))

class ControlChecks(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.prefs = Preferences(self.db)
        self.prefs.save(dict(name="O'Neil", theme="light", password="SYNTHETIC-MARKER",
                             token="SYNTHETIC-MARKER"))
        self.prefs.save(dict(name="সায়মা", theme="dark"))

    def test_no_secret_in_logical_export(self):
        self.assertNotIn("SYNTHETIC-MARKER", "\n".join(self.db.iterdump()))

    def test_sign_out_only_removes_selected_record(self):
        self.prefs.sign_out("O'Neil")
        self.assertEqual(self.prefs.lookup("O'Neil"), [])
        self.assertEqual(self.prefs.lookup("সায়মা"), [("dark",)])

    def test_literal_names(self):
        self.assertEqual(self.prefs.lookup("O'Neil"), [("light",)])
        for name in ("O", "%", "_", "", "unknown"):
            self.assertEqual(self.prefs.lookup(name), [])

    def test_rejected_input_does_not_change_data(self):
        for name, theme in [("  ", "dark"), (None, "dark"), ("a"*49,"dark"), ("O'Neil","other")]:
            with self.assertRaises(ValueError):
                self.prefs.save(dict(name=name, theme=theme))
        self.assertEqual(self.prefs.lookup("O'Neil"), [("light",)])

    def test_update_returns_one_row(self):
        self.prefs.save(dict(name="O'Neil", theme="dark"))
        self.assertEqual(self.prefs.lookup("O'Neil"), [("dark",)])

if __name__ == "__main__":
    unittest.main(verbosity=2)
