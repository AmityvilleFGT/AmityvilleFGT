PATH = "Pages/About-You/"
TITLE = "New here"
DESC = "Planning your first visit to Amityville Full Gospel Tabernacle? See what to expect and tell us a little about you."
R = "../../"
P = R + "Pages/assets/photos/"

BODY = f"""
    <section class="page-head">
      <div class="wrap">
        <h1>New here? We saved you a seat.</h1>
        <p>What to expect on your first visit, and a simple way to say hello.</p>
      </div>
    </section>

    <section>
      <div class="wrap split">
        <div>
          <h2>What to expect</h2>
          <ul class="ways">
            <li><a href="#tell-us"><strong>A warm welcome</strong><span>Greeters and ushers will meet you at the door and help you find a seat.</span></a></li>
            <li><a href="#tell-us"><strong>Spirit-filled worship</strong><span>Praise, prayer, the choir and preaching from the Word of God.</span></a></li>
            <li><a href="#tell-us"><strong>Come as you are</strong><span>There is no dress code. Many members dress up for Sunday, and you are welcome however you come.</span></a></li>
            <li><a href="#tell-us"><strong>For the whole family</strong><span class="tbc">Sunday school for children and adults starts before morning worship.</span></a></li>
          </ul>
        </div>
        <img class="photo round" src="{P}worship.jpg" alt="Members of the congregation worshipping during a service">
      </div>
    </section>

    <section class="alt">
      <div class="wrap">
        <h2>Service times</h2>
        <div class="times">
          <div><strong>Sunday worship</strong><span class="tbc">11:00 AM</span></div>
          <div><strong>Sunday school</strong><span class="tbc">9:30 AM</span></div>
          <div><strong>Bible study</strong><span class="tbc">Wednesday, 7:30 PM</span></div>
          <div><strong>Prayer</strong><span class="tbc">Friday, 7:00 PM</span></div>
        </div>
        <p class="note" style="margin-top:1rem">30 Brefni Street, Amityville, NY 11701. Highlighted times are samples until the church confirms them.</p>
      </div>
    </section>

    <section id="tell-us">
      <div class="wrap split top">
        <div>
          <h2>Tell us about you</h2>
          <p>We would love to know you and pray for you. Share as much or as little as you like. A member of our welcome team will reach out.</p>
        </div>
        <form class="card" data-subject="New here: tell us about you">
          <div class="row2">
            <div class="field"><label for="ay-name">Name</label><input id="ay-name" name="Name" required autocomplete="name"></div>
            <div class="field"><label for="ay-email">Email</label><input id="ay-email" name="Email" type="email" required autocomplete="email"></div>
          </div>
          <div class="field"><label for="ay-phone">Phone (optional)</label><input id="ay-phone" name="Phone" type="tel" autocomplete="tel"></div>
          <fieldset class="field checks">
            <legend>I would like to</legend>
            <label><input type="checkbox" name="Interest" value="Plan a visit"> Plan a visit</label>
            <label><input type="checkbox" name="Interest" value="Learn about membership"> Learn about membership</label>
            <label><input type="checkbox" name="Interest" value="Get involved in a ministry"> Get involved in a ministry</label>
            <label><input type="checkbox" name="Interest" value="Talk with a pastor"> Talk with a pastor</label>
          </fieldset>
          <div class="field"><label for="ay-msg">Prayer request or message</label><textarea id="ay-msg" name="Message"></textarea></div>
          <button class="btn btn-wine" type="submit">Send to the church</button>
          <p class="form-msg">Thank you. Your email app should open with your message ready to send.</p>
        </form>
      </div>
    </section>
"""
