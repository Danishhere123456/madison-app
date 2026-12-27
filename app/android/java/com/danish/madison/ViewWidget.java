package com.danish.madison;

import android.appwidget.AppWidgetManager;
import android.appwidget.AppWidgetProvider;
import android.content.BroadcastReceiver;
import android.content.Context;
import android.os.Bundle;

/** The view, on one page. */
public class ViewWidget extends AppWidgetProvider {
  @Override public void onUpdate(Context c, AppWidgetManager m, int[] ids) { again(c, true); }
  @Override public void onEnabled(Context c) { Tick.next(c); Pray.plan(c); }
  @Override public void onAppWidgetOptionsChanged(Context c, AppWidgetManager m, int id, Bundle o) { again(c, false); }
  /** A new widget first shows what is already known, then what the sky says now. */
  void again(Context c, boolean fresh) { Tick.next(c); Runnable end = held(goAsync(), 9000); if (fresh && System.currentTimeMillis() - Widgets.lastPaint > 60000) Widgets.paint(c, false, null); Widgets.paint(c, fresh, end); }
  /** Android waits only so long for a receiver, so it is let go in time whatever happens; the picture still arrives. */
  static Runnable held(final BroadcastReceiver.PendingResult r, long most) { final Runnable end = new Runnable() { boolean did; public synchronized void run() { if (!did) { did = true; try { r.finish(); } catch (Exception e) { /* already finished */ } } } }; Web.MAIN.postDelayed(end, most); return end; }
}
