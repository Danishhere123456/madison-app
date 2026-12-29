package com.danish.madison;

import android.app.AlarmManager;
import android.app.PendingIntent;
import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.os.PowerManager;

/** The app's only timer. It never wakes a sleeping phone and lets Android choose the moment. Painted widgets are renewed every five minutes while the phone is in use, and at the moment a new place is due; over the live
 *  wallpaper there is nothing to paint, the page asks for news itself whenever it is seen, and an hourly look that the prayer times are still fresh is enough. */
public class Tick extends BroadcastReceiver {
  static final long PAINT = 5 * 60000L, HOUR = 3600000L;
  static void next(Context c) {
    try {
      AlarmManager m = (AlarmManager) c.getSystemService(Context.ALARM_SERVICE); PendingIntent p = PendingIntent.getBroadcast(c, 5, new Intent(c, Tick.class).setAction("tick"), Widgets.NOW); long n = System.currentTimeMillis();
      if (!Widgets.painted(c) || Wall.saving(c)) { m.set(AlarmManager.RTC, n + HOUR, p); return; }
      long till = Store.obj(c, "spotBag").optLong("till"), at = till > n + 2000 && till < n + PAINT ? till + 1000 : n + PAINT;
      try { m.setExact(AlarmManager.RTC, at, p); } catch (SecurityException e) { m.set(AlarmManager.RTC, at, p); }
    } catch (Exception e) { Store.note(c, "the timer", e); }
  }
  @Override public void onReceive(Context c, Intent i) {
    next(c); Pray.plan(c); Here.look(c); if (Intent.ACTION_TIMEZONE_CHANGED.equals(i.getAction())) { Here.travelled(c); Widgets.glass(c); Widgets.list(c); Page.tell("window.__sync&&__sync()"); } long t = System.currentTimeMillis(); boolean awake = ((PowerManager) c.getSystemService(Context.POWER_SERVICE)).isInteractive(), old = t - Widgets.lastFresh > 6 * HOUR && t - Store.p(c).getLong("madFresh", 0) > 6 * HOUR;
    if ("tick".equals(i.getAction()) && !old && (!awake || !Widgets.painted(c))) return; if ("tick".equals(i.getAction()) && !Widgets.any(c) && !old) return;
    final Runnable end = ViewWidget.held(goAsync(), 25000); Widgets.paint(c, true, new Runnable() { public void run() { Store.p(App.me).edit().putLong("madFresh", System.currentTimeMillis()).apply(); Pray.plan(App.me); end.run(); } });
  }
}
