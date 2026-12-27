package com.danish.madison;

import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;

/** A touch on a widget, or on a notification's button. */
public class Act extends BroadcastReceiver {
  @Override public void onReceive(final Context c, Intent i) {
    final String a = String.valueOf(i.getAction()); Pulse.feel(c); int w = i.getIntExtra("w", 0); // a second tap is only handed over once the first is let go, so a touch on the picture is held just long enough to get the painter going
    final Runnable end = ViewWidget.held(goAsync(), "zone".equals(a) || "glass".equals(a) ? 800 : 7000);
    try {
      if ("zone".equals(a)) { Widgets.lively(c, "view", w, i.getFloatExtra("x", .5f), i.getFloatExtra("y", .5f), -1, false, end); return; }
      if ("glass".equals(a)) { Widgets.here(c, w, i.getSourceBounds()); Class<?> k = Widgets.kind(c, w); Wall.touched(c, k == RightWidget.class, k == LeftWidget.class); Wall.tell("window.__tap&&__tap()"); end.run(); return; }
      if ("five".equals(a)) { boolean o = Store.p(c).getBoolean("open" + w, false); Store.p(c).edit().putBoolean("open" + w, !o).apply(); Widgets.overlays(c); }
      else if ("mark".equals(a)) { int k = i.getIntExtra("i", 0); boolean on = Store.mark(c, i.getStringExtra("day"), k, w != 0); Widgets.overlays(c); Pray.plan(c); Page.tell("__sync&&__sync()"); Wall.tell("window.__sync&&__sync()"); Widgets.lively(c, "view", 0, -1, -1, on ? k : 9, false, end); return; }
      else if ("task".equals(a)) { String id = i.getStringExtra("id"); if (id != null) { boolean on = Store.tick(c, id); Widgets.list(c); Page.tell("__sync&&__sync()"); Wall.tell("window.__sync&&__sync()"); if (on) { Widgets.lively(c, "tasks", 0, -1, -1, -1, true, end); return; } Widgets.paint(c, false, end); return; } }
    } catch (Throwable e) { Store.note(c, a, e); }
    end.run();
  }
}
