window.PRAYER_DAY = {
  dateKey: "2026-08-26",
  monthFolder: "August",
  fileDay: 26,
  displayDate: "August 26th, 2026",
  title: "THE WALK ON THE ALTAR",
  sourceUrl: "rhministry.github.io/night_prayers/",
  prayers: [
    {
      text: "HEAVENLY FATHER, I very grateful for the manifold provision of YOUR HOLY SPIRIT and nourishments. Even when I didn't put YOU first place in my life, YOU still showed me mercy and came through for me. I adore YOU tonight in Jesus’ Name. Amen 🙏🙇🤲",
      scriptures: []
    },
    {
      text: "{Sing Psalms 103, 63 & 42 as Thanksgiving & Praises unto GOD ALMIGHTY}.",
      scriptures: []
    },
    {
      text: "Father, for every area of my life that I'm yet stubborn, hardened, or stiff-necked, refusing to give up my sins and do YOUR perfect will: please chatise me and humble me from tonight. Circumcise and excise out of me every leaven of pride, rebellion, stubbornness, disobedience, ignorance and arrogance tonight in Jesus' Name. Amen.",
      scriptures: [
      {
        reference: "Hebrews 12:5-11",
        verse: "And you have forgotten the exhortation which speaks to you as to sons: \"My son, do not despise the chastening of THE LORD, nor be discouraged when you are rebuked by HIM; for whom THE LORD loves HE chastens, and scourges every son whom HE receives.\" if you endure chastening, GOD deals with you as with sons; for what son is there whom a father does not chasten? But if you are without chastening, of which all have become partakers, then you are illegitimate and not sons. \n\nFurthermore, we have had human fathers who corrected us, and we paid them respect. Shall we not much more readily be in subjection to THE FATHER OF SPIRITS and live? For they indeed for a few days chastened us as seemed best to them, but HE for our profit, that we may be partakers of HIS HOLINESS. Now no chastening seems to be joyful for the present, but painful; nevertheless, afterward it yields the peaceable fruit of righteousness to those who have been trained by it."
      }
      ]
    },
    {
      text: "❗VERY IMPORTANT ❗\n{Pray the entire 📖Psalms 119 sincerely from your heart}\n❗VERY IMPORTANT ❗",
      scriptures: []
    },
    {
      text: "HOLY SPIRIT, while men chase after gold, while some pursue after silver. I desire a eternal relationship with YOU tonight. I want to walk with YOU as Enoch walked with YOU insomuch that he had the testimony that \"he pleased YOU and was not, because YOU took him\" (Hebrews 11:5)",
      scriptures: [
      {
        reference: "Hebrews 11:5",
        verse: "By faith Enoch was translated that he should not see death; and was not found, because GOD ALMIGHTY had translated him: for before his translation he had this testimony, that he pleased THE LORD."
      }
      ]
    },
    {
      text: "Oh HOLY GHOST, I have just one life to live. Please, take this one life I have and use it only for YOUR perfect will. Grant me grace me to surrender all to YOU and to remain obedient to YOU always. Teach me YOUR ways: teach me how to love like Jesus loved THE FATHER and HIS creatures in Jesus' Name. Amen🙏",
      scriptures: []
    },
    {
      text: "Father, in all my endeavors and ambitions on earth, I ask that “not my will but only YOUR perfect will shall be done in my life” in Jesus' Name. I submit, sacrifice and surrender all to YOUR total lordship. Take control over my vessels and use me to bring revival to my generations and beyond in Jesus' Name. Amen.",
      scriptures: []
    }
  ],
  footer: {
    note: "Only through daily and persistent prayers can a believer grow higher spiritually (Luke 18:1).\nTrue spiritual maturity begins when you can sustain a consistent prayer life that is built from discipline rather than fleeting motivation (Romans 12:11-12, 1Thess 5:17-19)",
    scriptures: [
      {
        reference: "Romans 12:11-12, 1Thessalonians 5:17,19,18",
        verse: "Not slothful in business;\nFervent in THE SPIRIT;\nServing THE LORD;\nRejoicing in hope;\nPatient in tribulation;\n\nContinuing steadfastly in prayer\nPray without ceasing.\nQuench not THE SPIRIT.\n\nIn every thing \"Give Thanks\": for this is the will of GOD ALMIGHTY in Christ Jesus concerning you."
      },
      {
        reference: "Matthew 26:41",
        verse: "(KJV)\nWatch and \"pray\", that ye enter not into temptation: THE SPIRIT indeed is willing, but the flesh is weak.\n\n(MSB)\nStay alert; be in \"prayer\" so you don't wander into temptation without even knowing you're in danger. There is a part of you that is eager, ready for anything in GOD. But there's another part that's as lazy as an old dog sleeping by the fire (your flesh).\""
      }
    ],
    ministry: "REVIVAL HUB MINISTRY",
    shortLink: "tinyurl.com/bdj8emcc"
  }
};

// Automatic sequential numbering for all prayers
if (window.PRAYER_DAY && Array.isArray(window.PRAYER_DAY.prayers)) {
  window.PRAYER_DAY.prayers.forEach((p, idx) => {
    p.number = idx + 1;
  });
}
