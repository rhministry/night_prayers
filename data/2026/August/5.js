window.PRAYER_DAY = {
  dateKey: "2026-08-05",
  monthFolder: "August",
  fileDay: 5,
  displayDate: "August 5th, 2026",
  title: "THE WALK ON THE ALTAR",
  sourceUrl: "rhministry.github.io/night_prayers/",
  prayers: [
    {
      text: "HEAVENLY FATHER, I thank YOU for loving me even while I was yet sinning, and that YOU saved me and redeemed me unto salvation with YOUR blood. Be Glorified forevermore in Jesus’ Name. Amen 🙏🙇🤲",
      scriptures: [
      ]
    },
    {
      text: "{Sing Psalms 103 as Thanksgiving unto GOD ALMIGHTY}.",
      scriptures: [
      ]
    },
    {
      text: "{Specifically thank GOD ALMIGHTY for specific things HE did for you and answers to prayers you received in the previous month of July. Show HIM you love and genuinely appreciate HIM☺🙏}.",
      scriptures: [
      ]
    },
    {
      text: "{Pray Psalm 42 sincerely from your heart}.",
      scriptures: [
      ]
    },
    {
      text: "{Pray Psalm 63 sincerely from your heart}.",
      scriptures: [
      ]
    },
    {
      text: "{Pray Psalm 119 sincerely from your heart}.",
      scriptures: [
      ]
    },
    {
      text: "RIGHTEOUS FATHER, it's a new month. Please I don't want to remain old self, make me truly born again tonight 🙏😭. Save me from {confess all sinful addictions you want THE HOLY SPIRIT to free you from tonight} in Jesus' Name. Amen.",
      scriptures: [
      ]
    },
    {
      text: "HOLY SPIRIT, while men chase after gold, while some pursue after silver. I desire a Eternal Relationship with YOU tonight. I want to walk with YOU as Enoch walked with YOU insomuch that he had the testimony that \"he pleased YOU and was not, because YOU took him\" (Hebrews 11:5) hebrews 11:5 by faith Enoch was translated that he should not see death; and was not found, because GOD ALMIGHTY had translated him: for before his translation he had this testimony, THAT HE PLEASED THE LORD.",
      scriptures: [
      ]
    },
    {
      text: "Oh HOLY GHOST, I have just one life to live. Please, take this one life I have and use it only for YOUR PERFECT WILL. Grant me Grace me to surrender all to YOU and to remain obedient to YOU always. Teach me YOUR ways: teach me how to Love like Jesus loved THE FATHER and HIS Creatures in Jesus' Name. Amen🙏",
      scriptures: [
      ]
    },
    {
      text: "FATHER, in all my endeavors and ambitions on earth, I ask that “Not my will but only YOUR PERFECT WILL shall be done in my life” in Jesus' Name. I submit, sacrifice and surrender all to YOUR TOTAL LORDSHIP. Take control over my vessels and use me to bring Revival to my generations and beyond in Jesus' Name. Amen.",
      scriptures: [
      ]
    }
  ],
  footer: {
    note: "Only through daily and persistent PRAYERS can a believer grow HIGHER spiritually (Luke 18:1)\nTrue spiritual maturity begins when you can sustain a consistent prayer life that is built from DISCIPLINE rather than fleeting motivation (Romans 12:11-12, 1Thess 5:17-19)",
    scriptures: [
      { reference: "Romans 12:11-12,1Thessalonians 5:17,19,18", verse: "Not slothful in business;\nFervent in THE SPIRIT;\nServing THE LORD;\nRejoicing in hope;\nPatient in tribulation;\n📌Continuing steadfastly in PRAYER\n📌PRAY Without Ceasing.\n📌Quench not THE SPIRIT.\nIn every thing \"GIVE THANKS\": for this is THE WILL OF GOD ALMIGHTY in Christ Jesus concerning you." },
      { reference: "Matthew 26:41", verse: "(KJV)\nWatch and \"PRAY\", that ye enter not into temptation: the Spirit indeed is WILLING, but the flesh is weak.\n(MSB)\nStay ALERT; be in \"PRAYER\" so you don't wander into temptation without even knowing you're in danger. 👉There is a part of you that is eager, ready for anything in GOD. But there's another part that's as lazy as an old dog sleeping by the fire (your flesh).\"👈\n📰 SOURCE:\n⛪✝ REVIVAL HUB MINISTRY\ntinyurl.com/bdj8emcc\n📓 PRAYER GUIDE\nrhministry.github.io/night_prayers/" }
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