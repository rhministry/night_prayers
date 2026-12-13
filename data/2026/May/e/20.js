window.PRAYER_DAY = {
  "dateKey": "2026-05-20",
  "monthFolder": "May",
  "fileDay": 20,
  "displayDate": "May 20th, 2026",
  "title": "The Walk on the Altar",
  "sourceUrl": "rhministry.github.io/night_prayers/",
  "prayers": [
    {"text":"FAITHFUL FATHER, I am humbly grateful for YOUR provisions tonight; some have food but cannot eat, others can eat with have no food. I have food and I can eat, all I have to say LORD is thank YOU 🙇🧎🏼🙏in Jesus' Name. Amen.","scriptures":[]},
    {"text":"FATHER, I am grateful for YOUR blessings of good health upon my life and family tonight. Be Glorified forever in Jesus' Name. Amen.","scriptures":[]},
    {"text":"oh JEHOVAH ALMIGHTY I worship YOU for YOUR faithfulness and unfailing Love upon my life. Despite my sins, YOU still Love me and chasten me back to repentance. Please, accept my worship tonight LORD in Jesus’ Name. Amen (Psalms 95:6).","scriptures":[]},
    {"text":"LORD, thank YOU so much because I know that despite the evil happening around me and my family, YOU remain our shield and buckler in Jesus' Name. Amen.","scriptures":[]},
    {"text":"{Begin to sincerely thank THE LORD from your heart for specific things HE has done for you since you started of the prayer program and much more which you're hoping in Faith that HE will do for you in Jesus' Name. Amen}.","scriptures":[]},
    {"text":"{Thank GOD ALMIGHTY specifically for each one of every person you interceded for in the previous days and Glorify HIS Name in Faith for saving them from sin and bringing them into salvation}.","scriptures":[]},
    {"text":"Sing Psalms 103 and pray Psalm 119","scriptures":[]},
    {"text":"HOLY SPIRIT, while men chase for gold, while some pursue after silver. I desire a Eternal Relationship with YOU tonight. I want to walk with YOU as Enoch walked with YOU insomuch that he had the testimony that \"he pleased YOU and was not, because YOU took him\" (Hebrews 11:5)","scriptures":[{"reference":"Hebrews 11:5","verse":"BY FAITH ENOCH WAS TRANSLATED THAT HE SHOULD NOT SEE DEATH; AND WAS NOT FOUND, BECAUSE GOD ALMIGHTY HAD TRANSLATED HIM: FOR BEFORE HIS TRANSLATION HE HAD THIS TESTIMONY, THAT HE PLEASED THE LORD."}]},
    {"text":"Oh HOLY GHOST, I have just one life to live. Please, take this one life I have and use it for YOUR WILL. Give me Grace me to surrender all to YOU and to remain obedient to YOU. Teach me YOUR ways: teach me how to Love like Jesus loved THE FATHER and HIS Creatures in Jesus' Name. Amen🙏","scriptures":[]},
    {"text":"FATHER thank YOU so much for sending YOUR only begotten Son, Jesus, to die for my sins and by whose stripes I am healed tonight from every infirmity in Jesus' Name {name every sickness you're battling and thank GOD ALMIGHTY in Faith believing that HE just healed you}.","scriptures":[{"reference":"1 Peter 2:24","verse":"WHO HIS OWN SELF BARE OUR SINS IN HIS OWN BODY ON THE TREE, THAT WE, BEING DEAD TO SINS, SHOULD LIVE UNTO RIGHTEOUSNESS: BY WHOSE STRIPES YE WERE HEALED."}]}
  ],
  "footer": {
    "note":"You don't start praying until you Thank GOD ALMIGHTY and Praise HIM first for HIS Goodness & Greatness.",
    "scriptures":[
      {"reference":"Psalms 100:4-5","verse":"Enter into HIS gates with THANKSGIVING, and into HIS courts with PRAISE: be thankful unto HIM, and bless HIS Name.\\nFor THE LORD is good; HIS Mercy is everlasting; and HIS Truth endureth to all generations."},
      {"reference":"1 Thessalonians 5:18-19","verse":"In every thing GIVE THANKS: for this is THE WILL OF GOD in Christ Jesus concerning you. Quench not the Spirit."}
    ],
    "ministry":"REVIVAL HUB MINISTRY",
    "shortLink":"tinyurl.com/bdj8emcc"
  }
};

// Generate prayer numbers automatically from their position.
window.PRAYER_DAY.prayers.forEach((prayer, index) => {
  prayer.number = index + 1;
});
