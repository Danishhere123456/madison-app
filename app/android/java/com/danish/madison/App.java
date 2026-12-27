package com.danish.madison;

import android.app.Application;
import android.app.NotificationManager;
import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.content.IntentFilter;

public class App extends Application {
  static App me;
  @Override public void onCreate() {
    super.onCreate(); me = this;
    final Thread.UncaughtExceptionHandler old = Thread.getDefaultUncaughtExceptionHandler();
    Thread.setDefaultUncaughtExceptionHandler(new Thread.UncaughtExceptionHandler() { public void uncaughtException(Thread t, Throwable e) { try { java.io.StringWriter s = new java.io.StringWriter(); e.printStackTrace(new java.io.PrintWriter(s)); Store.p(App.this).edit().putString("lastError", "stopped: " + s).commit(); } catch (Throwable x) { /* nothing more to do */ } if (old != null) old.uncaughtException(t, e); } });
    try { Class<?> k = Class.forName("android.app.NotificationChannel"); Object ch = k.getConstructor(String.class, CharSequence.class, int.class).newInstance("pray", "Prayers", 4); k.getMethod("setDescription", String.class).invoke(ch, "From the moment a prayer begins until you tap Prayed or its time is over"); NotificationManager.class.getMethod("createNotificationChannel", k).invoke(getSystemService(Context.NOTIFICATION_SERVICE), ch); } catch (Exception e) { Store.note(this, "alerts", e); }
    // while the app is still in memory, waking the phone brings the widgets up to date at once
    try { registerReceiver(new BroadcastReceiver() { @Override public void onReceive(Context c, Intent i) { if (!Widgets.any(App.this)) return; if (Widgets.painted(App.this)) { if (System.currentTimeMillis() - Widgets.lastPaint > Tick.PAINT) Widgets.paint(App.this, true, null); } else Widgets.overlays(App.this); } }, new IntentFilter(Intent.ACTION_USER_PRESENT)); } catch (Exception e) { Store.note(this, "waking", e); }
    Tick.next(this); Pray.plan(this);
  }
}
