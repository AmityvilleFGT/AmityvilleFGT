PATH = "Pages/About/"
TITLE = "About us"
DESC = "The story, pastors and Statement of Faith of Amityville Full Gospel Tabernacle, serving Amityville, New York since 1961."
R = "../../"
P = R + "Pages/assets/photos/"

FAITH = [
    "We believe in the Scriptures of the Old and the New Testaments as verbally inspired by God and inerrant in the original writing, and that they are of supreme and final authority in faith and life.",
    "We believe in one God, eternally existing in three Persons: Father, Son and Holy Spirit.",
    "We believe that Jesus Christ was begotten by the Holy Spirit, born of the Virgin Mary, and is true God and true Man.",
    "We believe that man was created in the image of God; that he sinned, and thereby incurred, not only physical death, but also that spiritual death which is separation from God; and that all human beings are born with a sinful nature, and in the case of those who reach moral responsibility, become sinners in thought, word, and deed.",
    "We believe that the Lord Jesus Christ died for our sins, according to the Scriptures, as a representative and substitutionary sacrifice; and that all who believe in Him are justified on the ground of His shed blood.",
    "We believe in the resurrection of the crucified body of our Lord, in His ascension into heaven, and in His present life there for us as High Priest and Advocate.",
    "We believe in &ldquo;that blessed hope&rdquo;, the personal return of our Lord and Saviour, Jesus Christ.",
    "We believe that all who receive by faith the Lord Jesus Christ are born again of the Holy Spirit, and thereby become the children of God.",
    "We believe it is the responsibility of every Christian to keep himself apart from forms of worldliness and selfishness in order that none &ldquo;put a stumbling block or occasion to fall in his brother&rsquo;s way&rdquo;.",
    "We believe in the bodily resurrection of the just and unjust, the everlasting blessedness of the saved, and the everlasting punishment of the lost.",
]
LIS = "\n          ".join(f"<li>{x}</li>" for x in FAITH)

BODY = f"""
    <section class="page-head">
      <div class="wrap">
        <h1>About us</h1>
        <p>A church family in Amityville, New York, organized in 1961.</p>
      </div>
    </section>

    <section>
      <div class="wrap split">
        <div>
          <h2>Our story</h2>
          <p>Amityville Full Gospel Tabernacle was organized in 1961. For more than six decades the church has gathered on Brefni Street to worship, to teach the Word of God and to serve its neighbours.</p>
          <p class="tbc">Add a short history here: the founding pastor, the first building, and key moments in the life of the church.</p>
          <p>Our motto, written on our seal, is our mission: <strong>Reach the heart, save the soul.</strong></p>
        </div>
        <img class="photo round" src="{P}congregation.jpg" alt="The congregation gathered together in the sanctuary">
      </div>
    </section>

    <section class="alt">
      <div class="wrap split">
        <img class="photo round" src="{P}pastors.jpg" alt="Photo of Bishop William H. Walker II and Lady Peggy L. Walker, coming soon">
        <div>
          <h2>Our pastors</h2>
          <p><strong>Bishop William H. Walker II</strong>, Senior Pastor, and <strong>Lady Peggy L. Walker</strong>, First Lady.</p>
          <p class="tbc">Add a short biography of the Bishop and Lady Walker: their calling, years of ministry and family.</p>
          <a class="btn btn-wine" href="{R}Pages/About-You/">Plan your visit</a>
        </div>
      </div>
    </section>

    <section>
      <div class="wrap">
        <h2>Statement of Faith</h2>
        <p class="lede">What we believe, as held by Amityville Full Gospel Tabernacle.</p>
        <ol class="faith">
          {LIS}
        </ol>
      </div>
    </section>
"""
