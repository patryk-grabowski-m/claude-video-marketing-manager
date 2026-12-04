window.SPEC = {
  id: 'demo-booking-night',
  title: 'Demo: clients book themselves',
  music: null,
  vo: {
    file: 'creatives/demo-booking-night/voiceover.wav',
    lines: [
      { id: 'a', at: 0.3, start: 0, dur: 3.12, text: "Your day hasn't started and clients are already messaging." },
      { id: 'b', at: 4.3, start: 3.97, dur: 3.59, text: 'With Acme Booking, they book appointments themselves, even at night.' },
      { id: 'c', at: 8.6, start: 8.29, dur: 3.08, text: 'Reminders go out automatically, so fewer people miss their visit.' },
      { id: 'd', at: 12.5, start: 12.15, dur: 1.42, text: 'Your whole week, on one screen.' },
      { id: 'e', at: 15.3, start: 14.37, dur: 0.61, text: 'Acme Booking.' },
    ],
  },
  scenes: [
    { type: 'hook', at: 0, lines: ["Your day hasn't started", 'and clients are <u>messaging</u>.'], cards: ['Note1', 'Note3', 'Note2'] },
    { type: 'screen', at: 'vo:b-0.3', kicker: '01 — Online booking', lines: ['Clients book <u>themselves</u>.'], box: 'Dashboard',
      view: [0, 0, 1440, 900], steps: [{ at: 'vo:b+0.9', view: [900, 220, 540, 380] }],
      clicks: [{ at: 'vo:b+2.2', x: 1118, y: 437 }], marks: [{ at: 'vo:b+2.4', rect: 'Dashboard_Booking' }] },
    { type: 'cards', at: 'vo:c-0.3', kicker: '02 — Reminders', lines: ['Fewer people', '<u>miss</u> their visit.'], cards: ['Note2', 'Dashboard_Today'], marks: [{ card: 0, at: 'vo:c+1.4' }] },
    { type: 'summary', at: 'vo:d-0.3', lines: ['Your whole week,', 'on <u>one screen</u>.'], cards: ['Dashboard', 'Dashboard_Stats', 'Dashboard_Booking', 'Note1', 'Dashboard_Today'] },
    { type: 'final', at: 'vo:e-1.5', logo: 'vo:e', cta: 'Book a demo', url: 'acme.example/demo' },
  ],
  end: 'vo:e.end+4.5',
};
