PATH = "Pages/Events/"
TITLE = "Events"
DESC = "The monthly calendar of services, Bible study and gatherings at Amityville Full Gospel Tabernacle."
R = "../../"
P = R + "Pages/assets/photos/"

BODY = f"""
    <section class="page-head">
      <div class="wrap">
        <h1>Events</h1>
        <p>Services, studies and gatherings, month by month.</p>
      </div>
    </section>

    <section>
      <div class="wrap">
        <div class="cal-head">
          <h2 id="cal-title">This month</h2>
          <div class="cal-nav">
            <button id="cal-prev" type="button" aria-label="Previous month">&lsaquo;</button>
            <button id="cal-next" type="button" aria-label="Next month">&rsaquo;</button>
          </div>
        </div>
        <div class="cal" id="calendar" aria-live="polite"></div>
        <p class="note" style="margin-top:1rem">Sunday worship 9:45 AM, Tuesday prayer 7:00 PM and Thursday Bible study 7:00 PM, every week.</p>
      </div>
    </section>

    <section class="alt">
      <div class="wrap split top">
        <div>
          <h2>Coming up</h2>
          <ul class="ev-list" data-upcoming="6"></ul>
        </div>
        <div>
          <img class="photo round" src="{P}events.jpg" alt="Church members gathered for a fellowship event">
          <p style="margin-top:1.25rem">Planning an event or want something added to the calendar? Email the church at <a data-church-email href="#"></a>.</p>
        </div>
      </div>
    </section>
"""
