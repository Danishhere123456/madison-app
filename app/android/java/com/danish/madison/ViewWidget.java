package com.danish.madison;

import android.appwidget.AppWidgetManager;
import android.appwidget.AppWidgetProvider;
import android.content.BroadcastReceiver;
import android.content.Context;
import android.os.Bundle;

/** The view, on one page. */
public class ViewWidget extends AppWidgetProvider {
  @Override public void onUpdate(Context c, AppWidgetManager m, int[] ids) { again(c, true, ids); }
  @Override public void onEnabled(Context c) { Tick.next(c); Pray.plan(c); }
  @Override public void onAppWidgetOptionsChanged(Context c, AppWidgetManager m, int id, Bundle o) { again(c, false, new int[] {id}); }
  @Override public void onDeleted(Context c, int[] ids) { Wall.fit(); }
  /** A new widget first shows what is already known, then what the sky says now. */
  void again(Context c, boolean fresh, int[] ids) { Tick.next(c); Wall.fit(); Widgets.glass(c); Runnable end = held(goAsync(), 7000); long t = System.currentTimeMillis(); if (!fresh || Widgets.lastFresh > t - 240000) { Widgets.paint(c, false, ids, end); return; } boolean known = true; for (int i : ids) known &= Widgets.seen.contains(i); if (!known) Widgets.paint(c, false, ids, null); Widgets.paint(c, true, null, end); }
  /** Android waits only so long for a receiver, so it is let go in time whatever happens; the picture still arrives. */
  static Runnable held(final BroadcastReceiver.PendingResult r, long most) { final Runnable end = new Runnable() { boolean did; public synchronized void run() { if (!did) { did = true; try { r.finish(); } catch (Exception e) { /* already finished */ } } } }; CLOCK.schedule(end, most, java.util.concurrent.TimeUnit.MILLISECONDS); return end; }
  /** Apart from the main thread, which may be busy just then. */
  private static final java.util.concurrent.ScheduledExecutorService CLOCK = java.util.concurrent.Executors.newSingleThreadScheduledExecutor();
}
