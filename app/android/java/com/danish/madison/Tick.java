package com.danish.madison;

import android.app.AlarmManager;
import android.app.PendingIntent;
import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.os.PowerManager;

/** Every five minutes while the phone is in use: ask for everything again and repaint. Asleep in a pocket it waits, and catches up the moment the phone wakes. */
public class Tick extends BroadcastReceiver {
  static final long FIVE = 300000;
  static void next(Context c) {
    try { AlarmManager m = (AlarmManager) c.getSystemService(Context.ALARM_SERVICE); long t = (System.currentTimeMillis() / FIVE + 1) * FIVE + 1500; if (!Widgets.any(c)) t += 11 * FIVE; PendingIntent p = PendingIntent.getBroadcast(c, 5, new Intent(c, Tick.class).setAction("tick"), Widgets.NOW); try { m.setExact(AlarmManager.RTC, t, p); } catch (SecurityException e) { m.set(AlarmManager.RTC, t, p); } } catch (Exception e) { Store.note(c, "five minute alarm", e); }
  }
  @Override public void onReceive(Context c, Intent i) {
    next(c); Pray.plan(c); boolean awake = ((PowerManager) c.getSystemService(Context.POWER_SERVICE)).isInteractive(); if ("tick".equals(i.getAction()) && !awake && System.currentTimeMillis() - Widgets.lastPaint < 3 * FIVE) return;
    final Runnable end = ViewWidget.held(goAsync(), 25000); if (Wall.live(c) && Wall.seen()) Wall.tell("window.__refresh&&__refresh()"); Widgets.paint(c, true, new Runnable() { public void run() { Pray.plan(App.me); end.run(); } });
  }
}
