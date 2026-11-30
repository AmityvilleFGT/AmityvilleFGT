PATH = "Pages/Outreach/"
TITLE = "Community outreach"
DESC = "How Amityville Full Gospel Tabernacle serves the Amityville community, and how you can volunteer."
R = "../../"
P = R + "Pages/assets/photos/"

BODY = f"""
    <section class="page-head">
      <div class="wrap">
        <h1>Community outreach</h1>
        <p>Reaching the heart of Amityville with the love of Christ, in word and in deed.</p>
      </div>
    </section>

    <section>
      <div class="wrap outreach">
        <article>
          <img class="photo round" src="{P}outreach-food.jpg" alt="Volunteers serving meals to neighbours">
          <div>
            <h2>Meals and pantry</h2>
            <p class="tbc">Our volunteers share hot meals and grocery bags with families and neighbours in need. Add the day, time and place of the pantry or community meal here.</p>
          </div>
        </article>
        <article>
          <img class="photo round" src="{P}outreach-youth.jpg" alt="Young people gathered for a youth ministry activity">
          <div>
            <h2>Youth and families</h2>
            <p class="tbc">Mentoring, youth gatherings and family events that help the next generation grow in faith. Add the youth ministry details here.</p>
          </div>
        </article>
        <article>
          <img class="photo round" src="{P}bible-study.jpg" alt="A small group studying the Bible together">
          <div>
            <h2>Prayer and visitation</h2>
            <p class="tbc">Visiting the sick, the shut in and those who are grieving, and praying with our neighbours. Add how to request a visit here.</p>
          </div>
        </article>
      </div>
    </section>

    <section class="alt" id="volunteer">
      <div class="wrap split top">
        <div>
          <h2>Serve with us</h2>
          <p>Every pair of hands makes a difference. Tell us where you would like to help and a ministry leader will contact you.</p>
          <blockquote class="verse">Let us not be weary in well doing: for in due season we shall reap, if we faint not.<cite>Galatians 6:9 (KJV)</cite></blockquote>
        </div>
        <form class="card" data-subject="Outreach volunteer">
          <div class="row2">
            <div class="field"><label for="o-name">Name</label><input id="o-name" name="Name" required autocomplete="name"></div>
            <div class="field"><label for="o-email">Email</label><input id="o-email" name="Email" type="email" required autocomplete="email"></div>
          </div>
          <div class="field"><label for="o-phone">Phone (optional)</label><input id="o-phone" name="Phone" type="tel" autocomplete="tel"></div>
          <fieldset class="field checks">
            <legend>I can help with</legend>
            <label><input type="checkbox" name="Help with" value="Meals and pantry"> Meals and pantry</label>
            <label><input type="checkbox" name="Help with" value="Youth and families"> Youth and families</label>
            <label><input type="checkbox" name="Help with" value="Prayer and visitation"> Prayer and visitation</label>
            <label><input type="checkbox" name="Help with" value="Wherever needed"> Wherever needed</label>
          </fieldset>
          <div class="field"><label for="o-msg">Message (optional)</label><textarea id="o-msg" name="Message"></textarea></div>
          <button class="btn btn-wine" type="submit">Sign up to volunteer</button>
          <p class="form-msg">Thank you. Your email app should open with your message ready to send.</p>
        </form>
      </div>
    </section>
"""
