PATH = "Pages/Counseling/"
TITLE = "Counseling"
DESC = "Meet the counselors of Amityville Full Gospel Tabernacle and book a one on one, marriage or premarital counseling session."
R = "../../"
P = R + "Pages/assets/photos/"


def person(n):
    return f"""<div class="person">
            <img src="{P}counselor-{n}.jpg" alt="Photo of counselor {n}, coming soon">
            <h3 class="tbc">Counselor name</h3>
            <p class="role">Ministry title</p>
            <p class="tbc">A short introduction: training, years serving, and the areas they help with.</p>
          </div>"""


BODY = f"""
    <section class="page-head">
      <div class="wrap">
        <h1>Meet our counselors</h1>
        <p>Biblical counsel and a listening ear. Book a session that fits your season of life.</p>
      </div>
    </section>

    <section>
      <div class="wrap">
        <h2>Sessions we offer</h2>
        <div class="sessions">
          <article>
            <h3>One on one</h3>
            <p>Private, prayerful counsel for life's questions, grief, stress, faith and family matters.</p>
          </article>
          <article>
            <h3>Marriage counseling</h3>
            <p>For couples who want to strengthen communication, heal hurts and grow together in Christ.</p>
          </article>
          <article>
            <h3>Premarital counseling</h3>
            <p>For engaged couples preparing for a marriage built on the Word of God.</p>
          </article>
        </div>
        <p class="note" style="margin-top:1rem">Sessions are confidential. Pastoral counseling is spiritual care and is not a replacement for medical or emergency services.</p>
      </div>
    </section>

    <section class="alt">
      <div class="wrap">
        <h2>Our counselors</h2>
        <div class="people">
          {person(1)}
          {person(2)}
          {person(3)}
        </div>
      </div>
    </section>

    <section id="book">
      <div class="wrap split top">
        <div>
          <h2>Book your session</h2>
          <p>Send a request and the counseling ministry will reply to confirm a date and time.</p>
          <img class="photo round" src="{P}counseling.jpg" alt="Two people talking together in a quiet, comfortable room">
        </div>
        <form class="card" data-subject="Counseling session request">
          <div class="row2">
            <div class="field"><label for="c-name">Name</label><input id="c-name" name="Name" required autocomplete="name"></div>
            <div class="field"><label for="c-email">Email</label><input id="c-email" name="Email" type="email" required autocomplete="email"></div>
          </div>
          <div class="row2">
            <div class="field"><label for="c-phone">Phone</label><input id="c-phone" name="Phone" type="tel" autocomplete="tel"></div>
            <div class="field"><label for="c-type">Session type</label>
              <select id="c-type" name="Session type" required>
                <option value="">Choose one</option>
                <option>One on one</option>
                <option>Marriage counseling</option>
                <option>Premarital counseling</option>
              </select></div>
          </div>
          <div class="row2">
            <div class="field"><label for="c-date">Preferred date</label><input id="c-date" name="Preferred date" type="date"></div>
            <div class="field"><label for="c-time">Preferred time</label>
              <select id="c-time" name="Preferred time">
                <option value="">Any time</option>
                <option>Morning</option>
                <option>Afternoon</option>
                <option>Evening</option>
              </select></div>
          </div>
          <div class="field"><label for="c-msg">Anything we should know (optional)</label><textarea id="c-msg" name="Notes"></textarea></div>
          <button class="btn btn-wine" type="submit">Request a session</button>
          <p class="form-msg">Thank you. Your email app should open with your request ready to send.</p>
        </form>
      </div>
    </section>
"""
