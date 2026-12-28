package com.danish.madison;

import android.content.Intent;
import android.os.Build;
import android.os.Bundle;

/** The whole app: the living picture, the clocks, the prayers, the tasks. */
public class Main extends Page {
  @Override String where() { return "tasks".equals(first) ? "#tasks" : "settings".equals(first) ? "#settings" : "day".equals(first) ? "#settings-day" : ""; }
  @Override protected void onCreate(Bundle b) {
    first = String.valueOf(getIntent().getAction()); super.onCreate(b);
    if (Build.VERSION.SDK_INT >= 33 && checkSelfPermission("android.permission.POST_NOTIFICATIONS") != 0 && !Store.p(this).getBoolean("asked", false)) { Store.p(this).edit().putBoolean("asked", true).apply(); requestPermissions(new String[] {"android.permission.POST_NOTIFICATIONS"}, 12); } else askPlace();
  }
  /** Once, after the question about notifications: where are you, for the prayer times? */
  private void askPlace() { if (Here.wanted(this) && !Here.may(this) && !Store.p(this).getBoolean("askedPlace", false)) { Store.p(this).edit().putBoolean("askedPlace", true).apply(); requestPermissions(new String[] {Here.ROUGH}, 15); } }
  @Override public void onRequestPermissionsResult(int q, String[] p, int[] r) { super.onRequestPermissionsResult(q, p, r); if (q == 12) askPlace(); }
  /** Called again from a widget. The page may only just be loading, or have been let go in the meantime: then it starts again at the right place. */
  @Override protected void onNewIntent(Intent i) {
    super.onNewIntent(i); setIntent(i); first = String.valueOf(i.getAction()); final String js = "settings".equals(first) ? "__app.show('settings')" : "day".equals(first) ? "__app.show('settings','day')" : "__sync(" + ("tasks".equals(first) ? "'tasks'" : "") + ")";
    try { web.w.evaluateJavascript("(function(){if(!window.__app)return 0;" + js + ";return 1})()", new android.webkit.ValueCallback<String>() { @Override public void onReceiveValue(String v) { if (!"1".equals(v) && !isFinishing()) make(); } }); } catch (Exception e) { make(); }
  }
}
