window.PRAYER_DAY = {
  "dateKey": "2025-10-22",
  "monthFolder": "October",
  "fileDay": 22,
  "displayDate": "October 22nd, 2025",
  "title": "A NIGHT FOR GENERAL REPENTANCE, REDEDICATION AND RECONCILIATION TO GOD ALMIGHTY",
  "sourceUrl": "rhministry.github.io/night_prayers/",
  "prayers": [
    {
      "text": "THE LORD is asking us today to come before HIM and speak to HIM from the heart. Like an unfaithful bride is to a Loving Groom, many of us have been to GOD. Now is the time to Reawaken that relationship you had with GOD. Now is the time to Submit yourself to GOD and pray to your LOVER. You have allowed several activities of this world to distract you — your work, your academics, your need for financial deliverance. GOD is saying that if only you would decide to come before HIS PRESENCE and pray a prayer from the heart, then and only then will HE hear and answer.  \nGOD is using this means to invite HIS children, HIS bride, back to intimacy again. You can’t refuse it. I want you tonight to open your heart to GOD and speak to HIM freely from the bottom of your heart. Let nothing stand as a distraction from this intimate session you want to have with YOUR HEAVENLY FATHER now.\nOpen your mouth and declare your faults; and for those who want to revive their relationship with HIM, now is the time to do so. Let this prayer be between you and GOD — and GOD reads the heart, so make sure it is Genuine.",
      "scriptures": [],
      "number": 1
    },
    {
      "text": "Confess Psalms 51 before continuing.",
      "scriptures": [],
      "number": 2
    },
    {
      "text": "{Use one minute to appreciate the mercies of GOD upon your life.}",
      "scriptures": [],
      "number": 3
    },
    {
      "text": "DECREE THESE : * I declare that I am a son/daughter of GOD; therefore, my life will reflect HIS LIGHT. * I refuse to be a walking contradiction to the Power of GOD. * I refuse for my life to be void of the Blessings of GOD. * I will be a living example of the Truth in THE WORD OF GOD, and men shall behold GOD'S Light through me and glorify my HEAVENLY FATHER. So shall it be, in Jesus’ Name. ________________",
      "scriptures": [],
      "number": 4
    }
  ]
};

// Automatic sequential numbering for all prayers
if (window.PRAYER_DAY && Array.isArray(window.PRAYER_DAY.prayers)) {
  window.PRAYER_DAY.prayers.forEach((p, idx) => {
    p.number = idx + 1;
  });
}
