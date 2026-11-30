/* ============================================================
   Church details and events. Edit this file to update the site.
   Weekly services repeat on their own; add one-off events below.
   ============================================================ */
window.CHURCH = {
  name: "Amityville Full Gospel Tabernacle",
  email: "Afgtpublicrelations1961@gmail.com",   // where website forms are sent
  address: "30 Brefni Street, Amityville, NY 11701",
  youtube: "https://www.youtube.com/@AFGTINC",
  /* Welcome video on the home page: paste the YouTube video id here
     (the part after "watch?v=" or "youtu.be/"), for example "dQw4w9WgXcQ".
     Leave it empty to show the "Welcome video coming soon" panel. */
  welcomeVideo: "",
  /* Template welcome video hosted with the site (made in Meta AI; rebuild with _video\make_welcome.sh).
     A YouTube id in welcomeVideo above takes priority over this file. */
  welcomeVideoFile: "video/welcome.mp4",
  welcomeVideoPoster: "video/welcome-poster.jpg"
};

/* Weekly services. These repeat automatically on the calendar.
   day: 0 = Sunday, 1 = Monday, 2 = Tuesday, ... 6 = Saturday. */
window.WEEKLY = [
  { day: 0, time: "9:45 AM", title: "Sunday worship", detail: "Morning worship service.", colour: "wine" },
  { day: 2, time: "7:00 PM", title: "Prayer", detail: "Tuesday prayer meeting.", colour: "palm" },
  { day: 4, time: "7:00 PM", title: "Bible study", detail: "Thursday Bible study.", colour: "wood" }
];

/* Events: date is YYYY-MM-DD. colour is optional: "wine" (default), "palm" or "wood". */
/* One-off events (special services, outreach, workshops). Date is YYYY-MM-DD.
   Example: { date: "2026-12-24", time: "7:00 PM", title: "Christmas Eve service", detail: "", colour: "wine" } */
window.EVENTS = [
];

/* Announcements shown on the Messages page, newest first. */
window.ANNOUNCEMENTS = [
  { date: "2026-11-29", title: "Our new website", body: "Welcome to the new home of Amityville Full Gospel Tabernacle online. Explore the pages and send us a message." }
];
