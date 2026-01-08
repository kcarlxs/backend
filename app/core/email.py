import os
import resend

resend.api_key = os.getenv("RESEND_API_KEY")

def send_confirmation_email(to_email: str, username: str):
    if not resend.api_key:
        return  

    try:
        params = {
            "from": "onboarding@resend.dev",
            "to": [to_email],
            "subject": "Welcome to the System, {username}!",
            "html": f"""
            <div style ="font-family: Arial, sans-serif; color: #333;">
                <h1>Hello, {username}!</h1>
                <p>Your registration was successful in <strong>Primo's System</strong>.</p>
                <p>You now have full access to the VIP Dashboard.</p>
                <br>
                <p><em>Happy coding!</em></p>
            </div>
            """
        }
        email = resend.Email.send(params)
        print(f"Email sent successfully! ID: {email.id}")
    except Exception as e:
        print(f"Failed to send email: {str(e)}")
    