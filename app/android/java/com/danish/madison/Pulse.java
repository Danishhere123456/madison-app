package com.danish.madison;

import android.content.Context;
import android.os.SystemClock;
import android.util.Log;
import java.util.concurrent.Executors;
import java.util.concurrent.ScheduledExecutorService;
import java.util.concurrent.TimeUnit;

/** Feels the app's pulse while a widget is being touched or painted. Android can put the painter to sleep at the very moment the app waits for it, and then both would wait for ever.
 *  When the main thread has been silent for a while and nobody has the app open, the app steps down by itself; the widgets keep their picture and the next touch or refresh starts it fresh. */
final class Pulse {
  private static final ScheduledExecutorService T = Executors.newSingleThreadScheduledExecutor();
  private static volatile long pong; private static volatile boolean open; private static long tick, until; private static boolean going, said;
  /** Is one of the app's own screens in front? Then it is never closed from here. */
  static void front(boolean on) { open = on; } static boolean front() { return open; }
  static void feel(final Context c0) {
    final Context c = c0.getApplicationContext();
    T.execute(new Runnable() { public void run() { until = SystemClock.elapsedRealtime() + 20000; if (going) return; going = true; said = false; tick = pong = SystemClock.elapsedRealtime(); beat(c); } });
  }
  private static void beat(final Context c) {
    long n = SystemClock.elapsedRealtime();
    // this thread slept too, so the whole app was asleep: start counting again
    if (n - tick > 2500) { pong = n; said = false; } tick = n; long quiet = n - pong;
    if (quiet > 3000 && !said) { said = true; StringBuilder s = new StringBuilder(); for (StackTraceElement e : Web.MAIN.getLooper().getThread().getStackTrace()) if (s.length() < 1800) s.append("\n  ").append(e); Log.w("Madison", "no pulse for " + quiet + " ms" + s); Store.p(c).edit().putString("noPulse", new java.util.Date() + s.toString()).commit(); }
    if (quiet < 1500) said = false;
    if (quiet > 8000 && !open && Math.abs(System.currentTimeMillis() - Store.p(c).getLong("steppedDown", 0)) > 60000) { Store.p(c).edit().putLong("steppedDown", System.currentTimeMillis()).commit(); Log.w("Madison", "stepping down"); android.os.Process.killProcess(android.os.Process.myPid()); return; }
    if (n > until && quiet < 1500 && !Engine.busy()) { going = false; return; }
    Web.MAIN.post(new Runnable() { public void run() { pong = SystemClock.elapsedRealtime(); } });
    T.schedule(new Runnable() { public void run() { beat(c); } }, 900, TimeUnit.MILLISECONDS);
  }
}
