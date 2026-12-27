package com.danish.madison;

import android.content.Intent;
import android.os.Build;
import android.os.Bundle;

/** The whole app: the living picture, the clocks, the prayers, the tasks. */
public class Main extends Page {
  @Override String where() { return "tasks".equals(first) ? "#tasks" : "settings".equals(first) ? "#settings" : "day".equals(first) ? "#settings-day" : ""; }
  @Override protected void onCreate(Bundle b) {
    first = String.valueOf(getIntent().getAction()); super.onCreate(b);
    if (Build.VERSION.SDK_INT >= 33 && checkSelfPermission("android.permission.POST_NOTIFICATIONS") != 0 && !Store.p(this).getBoolean("asked", false)) { Store.p(this).edit().putBoolean("asked", true).apply(); requestPermissions(new String[] {"android.permission.POST_NOTIFICATIONS"}, 12); }
  }
  @Override protected void onNewIntent(Intent i) { super.onNewIntent(i); setIntent(i); if ("settings".equals(i.getAction())) { web.run("window.__app&&__app.show('settings')"); return; } if ("day".equals(i.getAction())) { web.run("window.__app&&__app.show('settings','day')"); return; } web.run("window.__sync&&__sync(" + ("tasks".equals(i.getAction()) ? "'tasks'" : "") + ")"); }
}
