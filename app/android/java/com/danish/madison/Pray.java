package com.danish.madison;

import android.app.AlarmManager;
import android.app.Notification;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import java.util.List;

/** The prayer alerts: one when a prayer begins, one 15 minutes before it ends if it has not been ticked. Only the next one is ever set. */
public class Pray extends BroadcastReceiver {
  static final long LEAD = 15 * 60000L;
  static NotificationManager nm(Context c) { return (NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE); }
  static void clear(Context c) { nm(c).cancel(7); }

  static void plan(Context c) {
    try {
      long t = System.currentTimeMillis(), at = Long.MAX_VALUE; Store.Pr who = null; String what = "";
      for (Store.Pr p : Store.prayers(c)) { long[] e = {p.from, p.to - LEAD, p.to}; String[] n = {"start", "soon", "end"}; for (int k = 0; k < 3; k++) if (e[k] > t + 500 && e[k] < at) { at = e[k]; who = p; what = n[k]; } }
      if (who == null) return; AlarmManager m = (AlarmManager) c.getSystemService(Context.ALARM_SERVICE);
      PendingIntent p = PendingIntent.getBroadcast(c, 6, new Intent(c, Pray.class).setAction("at").putExtra("what", what).putExtra("i", who.i).putExtra("day", who.day).putExtra("from", who.from).putExtra("to", who.to), Widgets.NOW);
      try { m.setExactAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, at, p); } catch (SecurityException e) { m.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, at, p); }
    } catch (Exception e) { Store.note(c, "prayer alarm", e); }
  }
  @Override public void onReceive(Context c, Intent i) {
    String a = String.valueOf(i.getStringExtra("what")); int k = i.getIntExtra("i", 0); String day = i.getStringExtra("day"); long to = i.getLongExtra("to", 0), now = System.currentTimeMillis();
    try {
      boolean done = false; for (Store.Pr p : Store.prayers(c)) if (p.day.equals(day) && p.i == k) done = p.done; String n = Store.NAME[k];
      // an alert that comes far too late, after the phone was off, would only be noise
      if ("start".equals(a) && Store.on(c, "start") && !done && now < to - LEAD) tell(c, k, day, to, "Time for " + n, (k == 4 ? "Best before " : "Until ") + Store.clock(to));
      else if ("soon".equals(a) && Store.on(c, "end") && !done && now < to) tell(c, k, day, to, Math.max(1, Math.round((to - now) / 60000f)) + " minutes left for " + n, (k == 4 ? "Best before the middle of the night, " : "It ends at ") + Store.clock(to));
      else if ("end".equals(a)) clear(c);
    } catch (Exception e) { Store.note(c, "prayer alert", e); }
    plan(c); Widgets.overlays(c);
  }
  static void tell(Context c, int k, String day, long to, String title, String text) throws Exception {
    Notification.Builder b = Notification.Builder.class.getConstructor(Context.class, String.class).newInstance(c, "pray"); PendingIntent ok = PendingIntent.getBroadcast(c, 8, new Intent(c, Act.class).setAction("mark").putExtra("i", k).putExtra("day", day), Widgets.NOW);
    b.setSmallIcon(R.drawable.ic_note).setContentTitle(title).setContentText(text).setContentIntent(Widgets.open(c, false)).setAutoCancel(true).setColor(0xFF33408A).setCategory(Notification.CATEGORY_REMINDER).setVisibility(Notification.VISIBILITY_PUBLIC).setShowWhen(true).setLargeIcon(android.graphics.BitmapFactory.decodeResource(c.getResources(), Widgets.EM[k])).addAction(new Notification.Action.Builder(android.graphics.drawable.Icon.createWithResource(c, R.drawable.ok_l), "Prayed", ok).build());
    try { Notification.Builder.class.getMethod("setTimeoutAfter", long.class).invoke(b, Math.max(60000, to - System.currentTimeMillis())); } catch (Exception e) { /* it stays until it is wiped away */ }
    nm(c).notify(7, b.build());
  }
}
