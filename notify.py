import sqlite3
import os

DB_PATH = "data/news.db"

def check_negative_articles():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        SELECT title, sentiment
        FROM news
        WHERE sentiment = 'Negative'
        ORDER BY id DESC
        LIMIT 3
    """)
    rows = c.fetchall()
    conn.close()

    if rows:
        msg = "\n".join([r[0] for r in rows])
        # PowerShell toast notification
        powershell_cmd = f'''
        [Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] > $null
        $template = [Windows.UI.Notifications.ToastNotificationManager]::GetTemplateContent([Windows.UI.Notifications.ToastTemplateType]::ToastText02)
        $template.GetElementsByTagName("text")[0].AppendChild($template.CreateTextNode("⚠️ Negative News Detected")) > $null
        $template.GetElementsByTagName("text")[1].AppendChild($template.CreateTextNode("{msg}")) > $null
        $toast = [Windows.UI.Notifications.ToastNotification]::new($template)
        $notifier = [Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier("News Feedback")
        $notifier.Show($toast)
        '''
        os.system(f'powershell -Command "{powershell_cmd}"')
    else:
        print("✅ No negative articles found.")

if __name__ == "__main__":
    check_negative_articles()
