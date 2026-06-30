import sqlite3
from datetime import datetime
import os


class MailDatabase:

    def __init__(self, db_path="database/app.db"):
        self.db_path = db_path
        self.init_db()
        self.init_table()
    def connect(self):
        return sqlite3.connect(self.db_path)
    # ================= INIT =================
    def init_db(self):
        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS sender (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT,
            name TEXT,
            password TEXT,
            is_enable INTEGER DEFAULT 0,
            last_login TEXT
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS receiver (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            emp_id TEXT,
            name TEXT,
            department TEXT,
            is_enable INTEGER DEFAULT 0
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS scheduler (
            id INTEGER PRIMARY KEY,
            enable_auto_mail INTEGER DEFAULT 0,
            send_time TEXT
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS mail_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            time TEXT,
            sender TEXT,
            receiver TEXT,
            result TEXT,
            detail TEXT
        )
        """)

        # ensure scheduler row exists
        cursor.execute("SELECT COUNT(*) FROM scheduler")

        if cursor.fetchone()[0] == 0:
            cursor.execute("""
                                INSERT INTO scheduler(id, enable_auto_mail, send_time)
                                VALUES (1, 0, '09:00')
                                """)

        conn.commit()

    # ================= HISTORY =================
    def insert_history(self, sender, receiver, result, detail=""):

        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO mail_history(time, sender, receiver, result, detail)
            VALUES (?, ?, ?, ?, ?)
        """, (
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            sender,
            receiver,
            result,
            detail
        ))

        conn.commit()
        conn.close()

    def get_history(self):

        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT time, sender, receiver, result, detail
            FROM mail_history
            ORDER BY id DESC
        """)

        rows = cursor.fetchall()
        conn.close()

        return rows

    # ================= SENDER =================
    def get_senders(self):

        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT id, user_id, name, password, is_enable, last_login
            FROM sender
        """)

        rows = cursor.fetchall()
        conn.close()

        return rows

    def add_sender(self, user_id, name, password, is_enable=0):

        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO sender (user_id, name, password, is_enable)
            VALUES (?, ?, ?, ?)
        """, (user_id, name, password, is_enable))

        conn.commit()
        conn.close()

    def update_sender(self, sender_id, user_id, name, password=None):

        conn = self.connect()
        cursor = conn.cursor()

        if password:
            cursor.execute("""
                UPDATE sender
                SET user_id = ?, name = ?, password = ?
                WHERE id = ?
            """, (user_id, name, password, sender_id))
        else:
            cursor.execute("""
                UPDATE sender
                SET user_id = ?, name = ?
                WHERE id = ?
            """, (user_id, name, sender_id))

        conn.commit()
        conn.close()

    def get_sender_by_id(self, sender_id):

        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT id, user_id, name, password
            FROM sender
            WHERE id = ?
        """, (sender_id,))

        row = cursor.fetchone()
        conn.close()

        return row

    def delete_sender(self, id):

        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("DELETE FROM sender WHERE id=?", (id,))

        conn.commit()
        conn.close()

    def reset_all_senders(self):

        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE sender
            SET is_enable = 0
        """)

        conn.commit()
        conn.close()

    def update_sender_enable(self, sender_id, value):

        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE sender
            SET is_enable = ?
            WHERE id = ?
        """, (value, sender_id))

        conn.commit()
        conn.close()
    # ================= RECEIVER =================
    def get_receivers(self):

        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT id, emp_id, name, department, is_enable
            FROM receiver
        """)

        rows = cursor.fetchall()
        conn.close()

        return rows

    def add_receiver(self, emp_id, name, department):

        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO receiver(emp_id, name, department)
            VALUES (?, ?, ?)
        """, (emp_id, name, department))

        conn.commit()
        conn.close()

    def update_receiver(self, receiver_id, emp_id, name, department):

        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE receiver
            SET emp_id=?,
                name=?,
                department=?
            WHERE id = ?
        """, (emp_id, name, department, receiver_id))

        conn.commit()
        conn.close()

    def delete_receiver(self, id):

        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("DELETE FROM receiver WHERE id=?", (id,))

        conn.commit()
        conn.close()

    # ================= SCHEDULER =================
    def get_scheduler(self):

        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT enable_auto_mail, send_time
            FROM scheduler
            WHERE id=1
        """)

        row = cursor.fetchone()
        conn.close()

        return row

    def update_scheduler(self, enable, send_time):

        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE scheduler
            SET enable_auto_mail=?, send_time=?
            WHERE id=1
        """, (enable, send_time))

        conn.commit()
        conn.close()

    def get_receiver_by_id(self, receiver_id):

        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT id, emp_id, name, department, is_enable
            FROM receiver
            WHERE id = ?
        """, (receiver_id,))

        row = cursor.fetchone()
        conn.close()

        return row

    def reset_all_receivers(self):

        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE receiver
            SET is_enable = 0
        """)

        conn.commit()
        conn.close()

    def update_receiver_enable(self, receiver_id, value):

        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE receiver
            SET is_enable = ?
            WHERE id = ?
        """, (value, receiver_id))

        conn.commit()
        conn.close()

    def get_enable_sender(self):

        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT user_id, name, password
            FROM sender
            WHERE is_enable = 1
            LIMIT 1
        """)

        row = cursor.fetchone()
        conn.close()

        return row

    def get_enable_receivers(self):

        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT emp_id, name
            FROM receiver
            WHERE is_enable = 1
        """)

        rows = cursor.fetchall()
        conn.close()

        return rows

    ####=================TEMPLATE MAIL
    def init_table(self):
        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS email_template (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            template_name TEXT NOT NULL DEFAULT 'DEFAULT',
            subject TEXT NOT NULL,
            heading TEXT NOT NULL,
            closing TEXT,
            is_active INTEGER DEFAULT 1,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """)

        # =========================
        # INSERT DEFAULT TEMPLATE
        # =========================
        cursor.execute("""
        INSERT INTO email_template (
            template_name,
            subject,
            heading,
            closing
        )
        SELECT 'DEFAULT', 'Slot Error Report', 'Daily Slot Error Summary', ''
        WHERE NOT EXISTS (
            SELECT 1 FROM email_template WHERE template_name = 'DEFAULT'
        )
        """)

        conn.commit()
        conn.close()
    def get_active_template(self):
        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT id, template_name, subject, heading, closing
            FROM email_template
            WHERE is_active = 1
            ORDER BY id DESC
            LIMIT 1
        """)

        row = cursor.fetchone()
        conn.close()

        if not row:
            return None

        return {
            "id": row[0],
            "template_name": row[1],
            "subject": row[2],
            "heading": row[3],
            "closing": row[4] or ""
        }
    def update_template(self, template_id, subject, heading, closing):
        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE email_template
            SET subject = ?,
                heading = ?,
                closing = ?,
                updated_at = ?
            WHERE id = ?
        """, (
            subject.strip(),
            heading.strip(),
            closing.strip() if closing else "",
            datetime.now(),
            template_id
        ))

        conn.commit()
        conn.close()
    def set_active_template(self, template_id):
        conn = self.connect()
        cursor = conn.cursor()

        # reset all
        cursor.execute("UPDATE email_template SET is_active = 0")

        # set active
        cursor.execute("""
            UPDATE email_template
            SET is_active = 1,
                updated_at = ?
            WHERE id = ?
        """, (datetime.now(), template_id))

        conn.commit()
        conn.close()
    def create_template(self, name, subject, heading, closing=""):
        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO email_template (
                template_name,
                subject,
                heading,
                closing,
                is_active,
                created_at,
                updated_at
            )
            VALUES (?, ?, ?, ?, 1, ?, ?)
        """, (
            name,
            subject.strip(),
            heading.strip(),
            closing.strip() if closing else "",
            datetime.now(),
            datetime.now()
        ))

        conn.commit()
        conn.close()

    @staticmethod
    def render_email(template, body_html):

        html = f"""
        <html>
            <body>

                <h3>{template['heading']}</h3>

                {body_html}
        """

        if template["closing"]:
            html += f"<br><p>{template['closing']}</p>"

        html += """
            </body>
        </html>
        """

        return html
