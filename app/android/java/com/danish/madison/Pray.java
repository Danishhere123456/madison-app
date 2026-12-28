package com.danish.madison;

import android.app.AlarmManager;
import android.app.Notification;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import java.util.List;
import org.json.JSONObject;

/** The prayer alerts. Each prayer has one, from the moment it begins: it stays at the top, comes straight back when it is wiped away, rings once more 15 minutes before the end, and goes
 *  when the prayer is ticked, on the alert, in the widget or in the app, or when its time is over and it can no longer be prayed. Only the next moment is ever set as an alarm. */
public class Pray extends BroadcastReceiver {
  static final long LEAD = 15 * 60000L;
  static NotificationManager nm(Context c) { return (NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE); }
  static void clear(Context c) { nm(c).cancel(7); }

  static void plan(Context c) {
    keep(c, false);
    try {
      long t = System.currentTimeMillis(), at = Long.MAX_VALUE; Store.Pr who = null; String what = "";
      for (Store.Pr p : Store.prayers(c)) { long[] e = {p.from, p.to - LEAD, p.to}; String[] n = {"start", "soon", "end"}; for (int k = 0; k < 3; k++) if (e[k] > t + 500 && e[k] < at) { at = e[k]; who = p; what = n[k]; } }
      if (who == null) return; AlarmManager m = (AlarmManager) c.getSystemService(Context.ALARM_SERVICE);
      PendingIntent p = PendingIntent.getBroadcast(c, 6, new Intent(c, Pray.class).setAction("at").putExtra("what", what).putExtra("i", who.i).putExtra("day", who.day).putExtra("from", who.from).putExtra("to", who.to), Widgets.NOW);
      try { m.setExactAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, at, p); } catch (SecurityException e) { m.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, at, p); }
    } catch (Exception e) { Store.note(c, "prayer alarm", e); }
  }
  @Override public void onReceive(Context c, Intent i) {
    if ("wiped".equals(i.getAction())) { keep(c, true); return; }
    String a = String.valueOf(i.getStringExtra("what")); int k = i.getIntExtra("i", 0); String day = i.getStringExtra("day"); long to = i.getLongExtra("to", 0), now = System.currentTimeMillis();
    try {
      boolean done = false; for (Store.Pr p : Store.prayers(c)) if (p.day.equals(day) && p.i == k) done = p.done; String n = Store.NAME[k];
      // an alert that comes far too late, after the phone was off, would only be noise
      boolean one = "start".equals(a), two = "soon".equals(a);
      if ((one && Store.on(c, "start") || two && Store.on(c, "end")) && !done && now < to) { clear(c); JSONObject o = Store.obj(c, "stay"); o.put("" + k, new JSONObject().put("day", day).put("to", to)); Store.set(c, "stay", o.toString()); stay(c, k, day, to, true); }
      else if ("end".equals(a)) { clear(c); keep(c, true); }
    } catch (Exception e) { Store.note(c, "prayer alert", e); }
    plan(c); Widgets.overlays(c);
  }
  // ---- the one that stays ----
  static final int STAY = 20;
  /** Take away the ones that have been ticked and put the others back where they are missing: after a swipe, a restart of the phone or an update of the app. again: write them anew, because something about them changed. */
  static void keep(Context c, boolean again) {
    try {
      JSONObject o = Store.obj(c, "stay"), left = new JSONObject(); java.util.Set<Integer> up = new java.util.HashSet<Integer>();
      for (android.service.notification.StatusBarNotification n : nm(c).getActiveNotifications()) { up.add(n.getId()); if (n.getId() == 7 && did(c, n.getNotification().extras.getString("day", ""), n.getNotification().extras.getInt("k", 0))) clear(c); }
      // the prayer that is on right now always has its alert, even if the phone was off or asleep when it began
      long t = System.currentTimeMillis(); if (Store.on(c, "start")) for (Store.Pr p : Store.prayers(c)) if (t >= p.from + 1500 && t < p.to && !p.done) { JSONObject q = o.optJSONObject("" + p.i); if (q == null || !p.day.equals(q.optString("day"))) { q = new JSONObject().put("day", p.day).put("to", p.to); o.put("" + p.i, q); Store.set(c, "stay", o.toString()); stay(c, p.i, p.day, p.to, t - p.from < 4 * 60000L); up.add(STAY + p.i); } }
      for (int k = 0; k < 5; k++) { JSONObject q = o.optJSONObject("" + k); if (q == null) continue; String day = q.optString("day"); // somewhere else the same prayer begins and ends at another time
        Store.Pr mine = null; for (Store.Pr p : Store.prayers(c)) if (p.i == k && p.day.equals(day)) mine = p; boolean moved = false; if (mine != null) { if (t < mine.from - 1500) { nm(c).cancel(STAY + k); continue; } if (Math.abs(mine.to - q.optLong("to")) > 90000L) { q.put("to", mine.to); moved = true; } }
        if (did(c, day, k) || t >= end(c, k, q.optLong("to")) || !Store.on(c, "end") && !Store.on(c, "start")) { nm(c).cancel(STAY + k); continue; } left.put("" + k, q); if (again || moved || !up.contains(STAY + k)) stay(c, k, day, q.optLong("to"), false); }
      if (!left.toString().equals(Store.obj(c, "stay").toString())) Store.set(c, "stay", left.toString());
    } catch (Exception e) { Store.note(c, "the alert that stays", e); }
  }
  /** When it can truly no longer be prayed. For Isha that is not the middle of the night, which is only its best time, but the beginning of Fajr. */
  static long end(Context c, int k, long to) { if (k != 4) return to; long e = Long.MAX_VALUE; for (Store.Pr p : Store.prayers(c)) if (p.i == 0 && p.from >= to && p.from < e) e = p.from; return e - to < 12 * 3600000L ? e : to + 5 * 3600000L; }
  private static boolean did(Context c, String day, int k) { JSONObject d = Store.obj(c, "done").optJSONObject(day); return d != null && d.has(Store.FIVE[k]); }
  /** loud: it is new, so it may ring. When it only comes back or changes its words it is quiet. */
  private static void stay(Context c, int k, String day, long to, boolean loud) throws Exception {
    long now = System.currentTimeMillis(), end = end(c, k, to); if (now >= end) { nm(c).cancel(STAY + k); return; } boolean open = now < to, late = now >= to - LEAD; String n = Store.NAME[k], title = !open ? "Isha is still waiting" : late ? k == 4 ? "Isha is best before " + Store.clock(c, to) : n + " ends at " + Store.clock(c, to) : "Time for " + n;
    Notification.Builder b = base(c, k, day, to, title, !open ? "Until Fajr at " + Store.clock(c, end) + ", or until you tap Prayed" : late ? k == 4 ? "It can be prayed until Fajr at " + Store.clock(c, end) : "Goes when you tap Prayed, or when its time is over" : (k == 4 ? "Best before " : "Until ") + Store.clock(c, to) + ". Stays here until you tap Prayed"); PendingIntent back = PendingIntent.getBroadcast(c, 30 + k, new Intent(c, Pray.class).setAction("wiped").setData(android.net.Uri.parse("madison://wiped/" + k)), Widgets.NOW); b.setOngoing(true).setAutoCancel(false).setDeleteIntent(back).setPriority(Notification.PRIORITY_MAX).setSortKey(open ? "0" : "1"); b.getExtras().putBoolean("android.requestPromotedOngoing", true);
    if (open && late) { b.setWhen(to).setShowWhen(true).setUsesChronometer(true); try { Notification.Builder.class.getMethod("setChronometerCountDown", boolean.class).invoke(b, true); } catch (Exception e) { /* it counts up on Android 6 */ } } else if (open) b.setShowWhen(true); else b.setShowWhen(false);
    if (!loud) try { b.setOnlyAlertOnce(true).setGroup("quiet"); Notification.Builder.class.getMethod("setGroupAlertBehavior", int.class).invoke(b, 1); } catch (Exception e) { /* then it rings once more */ }
    // Android itself takes it away on the minute, even while the app is asleep
    try { Notification.Builder.class.getMethod("setTimeoutAfter", long.class).invoke(b, end - now); } catch (Exception e) { /* the alarm does it */ }
    Notification x = b.build(); x.flags |= Notification.FLAG_NO_CLEAR | Notification.FLAG_ONGOING_EVENT; nm(c).notify(STAY + k, x);
  }
  private static Notification.Builder base(Context c, int k, String day, long to, String title, String text) throws Exception {
    Notification.Builder b = Notification.Builder.class.getConstructor(Context.class, String.class).newInstance(c, "pray"); PendingIntent ok = PendingIntent.getBroadcast(c, 40 + k, new Intent(c, Act.class).setAction("mark").putExtra("i", k).putExtra("day", day), Widgets.NOW);
    b.setSmallIcon(R.drawable.ic_note).setContentTitle(title).setContentText(text).setContentIntent(Widgets.open(c, false)).setColor(0xFF33408A).setCategory(Notification.CATEGORY_REMINDER).setVisibility(Notification.VISIBILITY_PUBLIC).setShowWhen(true).setLargeIcon(android.graphics.BitmapFactory.decodeResource(c.getResources(), Widgets.EM[k])).addAction(new Notification.Action.Builder(android.graphics.drawable.Icon.createWithResource(c, R.drawable.ok_l), "Prayed", ok).build());
    b.getExtras().putInt("k", k); b.getExtras().putString("day", day); return b;
  }
}
