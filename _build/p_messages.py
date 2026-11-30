PATH = "Pages/Messages/"
TITLE = "Messages"
DESC = "Announcements from Amityville Full Gospel Tabernacle, and sign up for updates by email or text."
R = "../../"

BODY = """
    <section class="page-head">
      <div class="wrap">
        <h1>Notifications and messages</h1>
        <p>Church announcements, and a way to hear from us by email or text.</p>
      </div>
    </section>

    <section>
      <div class="wrap split top">
        <div>
          <h2>Announcements</h2>
          <div class="notes" id="announcements"></div>
          <h2 style="margin-top:2.5rem">Watch services online</h2>
          <p>Sermons and services from Amityville Full Gospel Tabernacle, including Bishop Walker's preaching, are on our YouTube channel.</p>
          <a class="btn btn-wine" href="https://www.youtube.com/@AFGTINC" rel="noopener">Watch on YouTube</a>
        </div>
        <form class="card" id="signup" data-subject="Sign up for church updates">
          <h2>Stay in touch</h2>
          <p>Get announcements, event reminders and prayer updates.</p>
          <div class="field"><label for="m-name">Name</label><input id="m-name" name="Name" required autocomplete="name"></div>
          <fieldset class="field checks">
            <legend>Send updates by</legend>
            <label><input type="checkbox" name="Send by" value="Email" checked> Email</label>
            <label><input type="checkbox" name="Send by" value="Text message"> Text message</label>
          </fieldset>
          <div class="row2">
            <div class="field"><label for="m-email">Email</label><input id="m-email" name="Email" type="email" autocomplete="email"></div>
            <div class="field"><label for="m-phone">Mobile number</label><input id="m-phone" name="Mobile" type="tel" autocomplete="tel"></div>
          </div>
          <p class="note">By giving a mobile number you agree to receive church text messages. Reply STOP at any time to opt out.</p>
          <button class="btn btn-wine" type="submit">Sign me up</button>
          <p class="form-msg">Thank you. Your email app should open with your sign up ready to send.</p>
        </form>
      </div>
    </section>
"""
