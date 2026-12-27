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
  static final long EVERY = 10 * 60000L, NET = 30 * 60000L;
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
  /** The line of the present moves on every ten minutes, but only while the phone is in use: this timer never wakes it. */
  static void next(Context c) { if (Widgets.ids(c, DayWidget.class).length == 0) return; try { AlarmManager m = (AlarmManager) c.getSystemService(Context.ALARM_SERVICE); m.set(AlarmManager.RTC, System.currentTimeMillis() + EVERY, PendingIntent.getBroadcast(c, 8, new Intent(c, DayWidget.class).setAction("day"), Widgets.NOW)); } catch (Exception e) { Store.note(c, "the schedule's timer", e); } }

  private static synchronized void draw(Context c) {
    AppWidgetManager m = AppWidgetManager.getInstance(c); Day d = Day.today(c); float den = Widgets.density(c);
    for (int id : Widgets.ids(c, DayWidget.class)) {
      int[] s = Widgets.size(c, id, 344, 172); float k = Math.min(den, (float) Math.sqrt(2.6e6 / (s[0] * s[1]))); RemoteViews v = new RemoteViews(c.getPackageName(), R.layout.day);
      v.setImageViewBitmap(R.id.pic, DayPic.paint(c, d, s[0], s[1], k, Widgets.round(c) / den)); v.setContentDescription(R.id.pic, d.words());
      v.setOnClickPendingIntent(R.id.pic, d.linked ? open(c) : PendingIntent.getActivity(c, 7, new Intent(c, Main.class).setAction("day").addFlags(Intent.FLAG_ACTIVITY_NEW_TASK), Widgets.NOW)); m.updateAppWidget(id, v);
    }
  }
  /** Outlook if it is there, else the phone's calendar. */
  private static PendingIntent open(Context c) {
    Intent i = c.getPackageManager().getLaunchIntentForPackage("com.microsoft.office.outlook"); if (i == null) i = new Intent(Intent.ACTION_VIEW, android.net.Uri.parse("content://com.android.calendar/time/" + System.currentTimeMillis())); return PendingIntent.getActivity(c, 8, i.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK), Widgets.NOW);
  }
}
