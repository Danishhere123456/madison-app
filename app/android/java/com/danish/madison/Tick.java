package com.danish.madison;

import android.app.AlarmManager;
import android.app.PendingIntent;
import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.os.PowerManager;

/** The app's only timer. It never wakes a sleeping phone and lets Android choose the moment. Painted widgets are renewed every twenty minutes while the phone is in use; over the live
 *  wallpaper there is nothing to paint, the page asks for news itself whenever it is seen, and an hourly look that the prayer times are still fresh is enough. */
public class Tick extends BroadcastReceiver {
  static final long PAINT = 20 * 60000L, HOUR = 3600000L;
  static void next(Context c) {
    try { AlarmManager m = (AlarmManager) c.getSystemService(Context.ALARM_SERVICE); m.set(AlarmManager.RTC, System.currentTimeMillis() + (Widgets.painted(c) && !Wall.saving(c) ? PAINT : HOUR), PendingIntent.getBroadcast(c, 5, new Intent(c, Tick.class).setAction("tick"), Widgets.NOW)); } catch (Exception e) { Store.note(c, "the timer", e); }
  }
  @Override public void onReceive(Context c, Intent i) {
    next(c); Pray.plan(c); Here.look(c); if (Intent.ACTION_TIMEZONE_CHANGED.equals(i.getAction())) { Here.travelled(c); Widgets.glass(c); Widgets.list(c); Page.tell("window.__sync&&__sync()"); } long t = System.currentTimeMillis(); boolean awake = ((PowerManager) c.getSystemService(Context.POWER_SERVICE)).isInteractive(), old = t - Widgets.lastFresh > 6 * HOUR && t - Store.p(c).getLong("madFresh", 0) > 6 * HOUR;
    if ("tick".equals(i.getAction()) && !old && (!awake || !Widgets.painted(c))) return; if ("tick".equals(i.getAction()) && !Widgets.any(c) && !old) return;
    final Runnable end = ViewWidget.held(goAsync(), 25000); Widgets.paint(c, true, new Runnable() { public void run() { Store.p(App.me).edit().putLong("madFresh", System.currentTimeMillis()).apply(); Pray.plan(App.me); end.run(); } });
  }
}
