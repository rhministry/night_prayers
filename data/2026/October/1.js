window.PRAYER_DAY = {
  dateKey: "2026-10-01",
  monthFolder: "October",
  fileDay: 1,
  displayDate: "October 1st, 2026",
  title: "THE WALK ON THE ALTAR",
  sourceUrl: "rhministry.github.io/night_prayers/",
  prayers: [
    {
      text: "Father, I am very grateful for YOUR manifold mercies and wonders poured on me and my family during the space of last month. Not because I am righteous or perfect, but because YOU love me genuinely. Be magnified and adored above all forevermore in Jesus’ Name. Amen 🙏🙇🤲",
      scriptures: []
    },
    {
      text: "{Sing Psalms 103 & 18 as Thanksgiving unto GOD ALMIGHTY}.",
      scriptures: []
    },
    {
      text: "{Specifically thank GOD ALMIGHTY for specific things HE did for you during August last month and answers to prayers you received. Show HIM you are truly grateful 🙏}.",
      scriptures: []
    },
    {
      text: "{Tell GOD ALMIGHTY your heart desires for this new month of October, then Thank HIM in faith for answering your prayers according to HIS PERFECT WILL & PERFECT TIMING in Jesus' Name. Amen}.",
      scriptures: []
    },
    {
      text: "{Intercede one by one for all your friends, enemies and family members alike who are still living in sin and beg THE HOLY GHOST to arrest them and deliver them from the clutches of sin just the way Saul was arrested on his way to Damascus to become a mighty Evangelist for GOD ALMIGHTY} in Jesus' Name. Amen.",
      scriptures: []
    },
    {
      text: "HOLY GHOST, arise tonight and awake the Samsons of our generations. Tonight, I plead on behalf of as many of them whose hairs Delilah have shaved, please have mercy upon them tonight. Give them a second chance. Encounter them once again! Purge them! Try them and re-enlist the genuinely repentant back to YOUR army and to the battleground in Jesus' Name. Amen",
      scriptures: []
    },
    {
      text: "{Pray Psalms 119}.",
      scriptures: []
    },
    {
      text: "{Pray Psalms 139:23-24 and Psalm 40. Focus on verses 7-10}.",
      scriptures: [
        {
          reference: "Psalms 139:23-24",
          verse: "Search me, O GOD, and know my heart: try me, and know my thoughts: see if there be any wicked way in me, and lead me in the way everlasting."
        },
        {
          reference: "Psalm 40:7-11",
          verse: "Then I said, \"behold, I come in the volume of the books as it is written of me: I delight to do YOUR will O my GOD, and YOUR law is within my heart. I have proclaimed the good news of righteousness in the great assembly;\n\nindeed, I do not restrain my lips, O lord, YOU YOURSELF know.\n\nI have not hidden YOUR righteousness within my heart; I have declared YOUR faithfulness and YOUR salvation; I have not concealed YOUR lovingkindness and YOUR truth from the great assembly.”\n\ndo not withhold YOUR tender mercies from me, O lord; let YOUR lovingkindness and YOUR truth continually preserve me.”"
        }
      ]
    },
    {
      text: "{Pray for the peace of your nation (especially Nigeria) and ask THE HOLY GHOST to enforce HIS PERFECT WILL in the coming Election in Nigeria in Jesus’ Name. Amen}.",
      scriptures: []
    },
    {
      text: "HOLY SPIRIT, while men chase for gold, while some pursue after silver. I desire an eternal relationship with YOU tonight. I want to walk with YOU as Enoch walked with YOU insomuch that he had the testimony that \"he pleased YOU and was not, because YOU took him\" (Hebrews 11:5)",
      scriptures: [
        {
          reference: "Hebrews 11:5",
          verse: "By faith Enoch was translated that he should not see death; and was not found, because GOD ALMIGHTY had translated him: for before his translation he had this testimony, that he pleased THE LORD."
        }
      ]
    },
    {
      text: "Oh HOLY GHOST, I have just one life to live. Please, take this one life I have and use it for YOUR perfect will. Give me grace to surrender all to YOU and to remain obedient to YOU. Teach me YOUR ways: teach me how to love like Jesus loved THE FATHER and HIS creatures in Jesus' Name. Amen🙏",
      scriptures: []
    },
    {
      text: "Father, in all my endeavors and ambitions on earth, I ask that “not my will but only YOUR perfect will shall be done in my life” in Jesus' Name. I submit, sacrifice and surrender all to YOUR total lordship. Take control over my vessels and use me to bring revival to my generation in Jesus' Name. Amen.",
      scriptures: []
    }
  ],
  footer: {
    note: "Only through daily and persistent prayers can a believer grow higher spiritually (Luke 18:1).\nTrue spiritual maturity begins when you can sustain a consistent prayer life that is built from discipline rather than fleeting motivation (Romans 12:11-12, 1Thess 5:17-19)",
    scriptures: [
      {
        reference: "Romans 12:11-12, 1Thessalonians 5:17,19,18",
        verse: "Not slothful in business;\nfervent in THE SPIRIT;\nserving THE LORD;\nrejoicing in hope;\npatient in tribulation;\n\n📌continuing steadfastly in prayer\n📌pray without ceasing.\n📌quench not THE SPIRIT.\n\nin every thing \"give thanks\": for this is the will of GOD ALMIGHTY in Christ Jesus concerning you."
      },
      {
        reference: "Matthew 26:41",
        verse: "(KJV)\nwatch and \"pray\", that ye enter not into temptation: THE SPIRIT indeed is willing, but the flesh is weak.\n\n(MSB)\nstay alert; be in \"prayer\" so you don't wander into temptation without even knowing you're in danger. 👉there is a part of you that is eager, ready for anything in GOD. But there's another part that's as lazy as an old dog sleeping by the fire (your flesh).\"👈"
      },
      {
        reference: "Hebrews 5:7-10",
        verse: "During the days of Jesus' life on earth, He offered up \"prayers\" and petitions with loud cries and tears to the one WHO could save Him from death, and He was heard because of His godly fear.\n\nAlthough He was a son, He learned obedience from what He suffered and, once \"made perfect\", He became the source of eternal salvation for all who obey Him...\n\n📌👉and was designated by GOD ALMIGHTY to be high priest in the order of Melchizedek.👈"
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
