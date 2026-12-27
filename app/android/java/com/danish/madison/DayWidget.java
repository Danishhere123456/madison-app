package com.danish.madison;

import android.app.AlarmManager;
import android.app.PendingIntent;
import android.appwidget.AppWidgetManager;
import android.appwidget.AppWidgetProvider;
import android.content.Context;
import android.content.Intent;
import android.os.Bundle;
import android.view.View;
import android.widget.RemoteViews;

/** Today's schedule: the day as one wide picture of Madison, from the morning light on the left to the night on the right, with what the calendar holds set down at its time. */
public class DayWidget extends AppWidgetProvider {
  static final long EVERY = 5 * 60000L, NET = 30 * 60000L;
  @Override public void onUpdate(Context c, AppWidgetManager m, int[] ids) { next(c); later(c, true); }
  @Override public void onEnabled(Context c) { next(c); }
  @Override public void onAppWidgetOptionsChanged(Context c, AppWidgetManager m, int id, Bundle o) { later(c, false); }
  @Override public void onReceive(Context c, Intent i) { if ("day".equals(i.getAction())) { next(c); later(c, true); return; } if (Intent.ACTION_PROVIDER_CHANGED.equals(i.getAction())) { later(c, false); return; } super.onReceive(c, i); }

  /** Draw again: at once with what is known, then with fresh news from the calendar link, if there is one and it is old. Never on the main thread. */
  private void later(final Context c0, final boolean ask) {
    final Context c = c0.getApplicationContext(); if (Widgets.ids(c, DayWidget.class).length == 0) return; final Runnable end = ViewWidget.held(goAsync(), 9000);
    Web.NET.execute(new Runnable() { public void run() { try { draw(c); if (ask && Day.old(c, NET)) { if (Day.fetch(c)) draw(c); } } catch (Throwable e) { Store.note(c, "today's schedule", e); } finally { end.run(); } } });
  }
  static void all(final Context c) { if (Widgets.ids(c, DayWidget.class).length == 0) return; next(c); Web.NET.execute(new Runnable() { public void run() { try { draw(c); } catch (Throwable e) { Store.note(c, "today's schedule", e); } } }); }
  /** While the home screen is in sight the live scene moves the line of the present on every minute. Without it this timer does, every five, and never wakes the phone. */
  static void next(Context c) { if (Widgets.ids(c, DayWidget.class).length == 0) return; try { AlarmManager m = (AlarmManager) c.getSystemService(Context.ALARM_SERVICE); m.set(AlarmManager.RTC, System.currentTimeMillis() + EVERY, PendingIntent.getBroadcast(c, 8, new Intent(c, DayWidget.class).setAction("day"), Widgets.NOW)); } catch (Exception e) { Store.note(c, "the schedule's timer", e); } }

  private static final java.util.Map<Integer, String> set = new java.util.HashMap<Integer, String>();
  private static synchronized void draw(Context c) {
    AppWidgetManager m = AppWidgetManager.getInstance(c); Day d = Day.today(c); float den = Widgets.density(c); boolean calm = "saver".equals(Store.get(c, "wallPace")) || Wall.saving(c);
    for (int id : Widgets.ids(c, DayWidget.class)) {
      int[] s = Widgets.size(c, id, 344, 172); float k = Math.min(den, (float) Math.sqrt(1.25e6 / (s[0] * s[1]))); RemoteViews v = new RemoteViews(c.getPackageName(), R.layout.day); DayPic q = DayPic.paint(c, d, s[0], s[1], k, Widgets.round(c) / den); String sign = s[0] + "x" + s[1] + calm + q.moves + d.linked;
      v.setImageViewBitmap(R.id.back, q.back); v.setImageViewBitmap(R.id.pic, q.front); v.setContentDescription(R.id.pic, d.words()); boolean on = q.ny > 0 && !calm; v.setViewVisibility(R.id.nowbox, on ? View.VISIBLE : View.GONE); if (on) place(v, R.id.nowbox, den, s, q.nx - 13, q.ny - 13, 26, 26);
      // what moves is only set anew when something about it changed, or it would start over every minute
      if (sign.equals(set.get(id))) { m.partiallyUpdateAppWidget(id, v); continue; }
      v.removeAllViews(R.id.sky); if (!calm) for (DayPic.Move o : q.moves) { int l = c.getResources().getIdentifier(o.what, "layout", c.getPackageName()); if (l == 0) continue; RemoteViews z = new RemoteViews(c.getPackageName(), R.layout.pad); place(z, R.id.pad, den, s, o.x, o.y, o.w, o.h); z.addView(R.id.pad, new RemoteViews(c.getPackageName(), l)); v.addView(R.id.sky, z); }
      v.setOnClickPendingIntent(R.id.pic, d.linked ? open(c) : PendingIntent.getActivity(c, 7, new Intent(c, Main.class).setAction("day").addFlags(Intent.FLAG_ACTIVITY_NEW_TASK), Widgets.NOW)); m.updateAppWidget(id, v); set.put(id, sign);
    }
  }
  private static void place(RemoteViews v, int id, float den, int[] s, float x, float y, float w, float h) { v.setViewPadding(id, Math.round(x * den), Math.round(y * den), Math.round((s[0] - x - w) * den), Math.round((s[1] - y - h) * den)); }
  /** Outlook if it is there, else the phone's calendar. */
  private static PendingIntent open(Context c) {
    Intent i = c.getPackageManager().getLaunchIntentForPackage("com.microsoft.office.outlook"); if (i == null) i = new Intent(Intent.ACTION_VIEW, android.net.Uri.parse("content://com.android.calendar/time/" + System.currentTimeMillis())); return PendingIntent.getActivity(c, 8, i.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK), Widgets.NOW);
  }
}
