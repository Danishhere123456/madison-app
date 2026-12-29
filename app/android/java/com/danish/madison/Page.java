package com.danish.madison;

import android.app.Activity;
import android.app.AlarmManager;
import android.app.NotificationManager;
import android.appwidget.AppWidgetManager;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.graphics.Color;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.PowerManager;
import android.speech.RecognizerIntent;
import android.view.HapticFeedbackConstants;
import android.view.View;
import android.view.WindowInsets;
import android.view.inputmethod.InputMethodManager;
import android.webkit.JavascriptInterface;
import android.webkit.ValueCallback;
import android.widget.FrameLayout;
import android.widget.Toast;
import java.lang.ref.WeakReference;
import java.util.ArrayList;
import org.json.JSONObject;

/** A screen of the app. Main shows all of it, Quick only the box for adding tasks. */
public abstract class Page extends Activity {
  static WeakReference<Page> on = new WeakReference<Page>(null);
  Web web; FrameLayout box; int top = 28, bottom = 12; boolean stale; String first = "";
  abstract String where();
  static void tell(String js) { Page p = on.get(); if (p != null && p.web != null) p.web.run(js); }

  @Override protected void onCreate(Bundle b) {
    super.onCreate(b);
    getWindow().getDecorView().setSystemUiVisibility(View.SYSTEM_UI_FLAG_LAYOUT_STABLE | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
    try { android.view.WindowManager.LayoutParams a = getWindow().getAttributes(); a.getClass().getField("layoutInDisplayCutoutMode").setInt(a, 1); getWindow().setAttributes(a); } catch (Exception e) { /* older phones have no cutout */ }
    box = new FrameLayout(this); setContentView(box); make();
    box.setOnApplyWindowInsetsListener(new View.OnApplyWindowInsetsListener() { @Override public WindowInsets onApplyWindowInsets(View v, WindowInsets i) {
      float d = getResources().getDisplayMetrics().density; int t = Math.round(i.getSystemWindowInsetTop() / d), low = Math.round(i.getSystemWindowInsetBottom() / d); boolean keys = low > 110;
      FrameLayout.LayoutParams p = (FrameLayout.LayoutParams) web.w.getLayoutParams(); int m = keys ? i.getSystemWindowInsetBottom() : 0; if (p.bottomMargin != m) { p.bottomMargin = m; web.w.setLayoutParams(p); }
      if (t != top || !keys && low != bottom) { top = t; if (!keys) bottom = low; web.run("(function(r){if(r){r.style.setProperty('--top','" + Math.max(8, top) + "px');r.style.setProperty('--bot','" + bottom + "px')}})(document.documentElement)"); } return i;
    } });
  }
  void make() { box.removeAllViews(); web = new Hands(); web.w.setBackgroundColor(this instanceof Quick ? Color.TRANSPARENT : 0xFF1B2350); box.addView(web.w, new FrameLayout.LayoutParams(-1, -1)); web.w.loadUrl(Web.ROOT + "index.html" + where()); }
  @Override protected void onResume() { super.onResume(); Pulse.front(true); on = new WeakReference<Page>(this); Here.look(getApplicationContext()); if (web.w != null) { web.w.onResume(); web.w.resumeTimers(); } web.run("window.__resume&&__resume()"); }
  @Override protected void onPause() { super.onPause(); if (web.w != null) web.w.onPause(); }
  @Override protected void onStop() { super.onStop(); Pulse.front(false); if (stale) { stale = false; Pray.plan(this); Widgets.paint(getApplicationContext(), false, null); } }
  @Override protected void onDestroy() { super.onDestroy(); if (on.get() == this) on.clear(); box.removeAllViews(); web.end(); }
  @Override public void onBackPressed() { if (web.w == null) { finish(); return; } web.w.evaluateJavascript("window.__back?__back():false", new ValueCallback<String>() { @Override public void onReceiveValue(String v) { if (!"true".equals(v)) finish(); } }); }
  @Override protected void onActivityResult(int q, int r, Intent i) { super.onActivityResult(q, r, i); if (q == 13) { if (r == RESULT_OK && i != null && i.getData() != null) Wall.photo(getApplicationContext(), i.getData()); return; } if (q != 11) return; ArrayList<String> l = r == RESULT_OK && i != null ? i.getStringArrayListExtra(RecognizerIntent.EXTRA_RESULTS) : null; web.run("window.__heard&&__heard(" + (l == null || l.isEmpty() ? "null" : JSONObject.quote(l.get(0))) + ")"); }
  @Override public void onRequestPermissionsResult(int q, String[] p, int[] r) { super.onRequestPermissionsResult(q, p, r); if (q == 15 || q == 16) { Here.look(getApplicationContext()); web.run("window.__options&&__options()"); return; } if (q == 14) { DayWidget.all(getApplicationContext()); web.run("window.__options&&__options()"); } }
  void go(Intent i) { try { startActivity(i); } catch (Exception e) { Toast.makeText(this, "Your phone has no page for this", Toast.LENGTH_SHORT).show(); } }

  /** What only the screen can do for its page. */
  final class Hands extends Web {
    Hands() { super(Page.this, Page.this); }
    @Override void lost() { MAIN.post(new Runnable() { public void run() { if (!isFinishing()) { end(); make(); } } }); }
    private void ui(Runnable r) { runOnUiThread(r); }
    @JavascriptInterface public String insets() { return "{\"top\":" + Math.max(8, top) + ",\"bottom\":" + bottom + "}"; }
    @JavascriptInterface public void haptic(final String k) { ui(new Runnable() { public void run() { if (w != null) w.performHapticFeedback("bump".equals(k) ? HapticFeedbackConstants.LONG_PRESS : "done".equals(k) ? HapticFeedbackConstants.VIRTUAL_KEY : HapticFeedbackConstants.KEYBOARD_TAP); } }); }
    @JavascriptInterface public void sheet(boolean open) {}
    @JavascriptInterface public void changed(final String k) { stale = true; ui(new Runnable() { public void run() { if ("tasks".equals(k)) Widgets.list(c); else if ("soon".equals(k)) Widgets.minute(c); else { if ("set".equals(k)) Widgets.glass(c); Widgets.overlays(c); Pray.plan(c); } } }); }
    @JavascriptInterface public void listen() { ui(new Runnable() { public void run() { try { startActivityForResult(new Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH).putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL, RecognizerIntent.LANGUAGE_MODEL_FREE_FORM).putExtra(RecognizerIntent.EXTRA_PROMPT, "Say everything you need to do").putExtra("android.speech.extra.SPEECH_INPUT_COMPLETE_SILENCE_LENGTH_MILLIS", 3500L).putExtra("android.speech.extra.SPEECH_INPUT_POSSIBLY_COMPLETE_SILENCE_LENGTH_MILLIS", 3000L), 11); } catch (Exception e) { Toast.makeText(Page.this, "Voice typing is not set up on this phone. The microphone on your keyboard works too.", Toast.LENGTH_LONG).show(); } } }); }
    @JavascriptInterface public void keyboard() { ui(new Runnable() { public void run() { if (w == null) return; w.requestFocus(); ((InputMethodManager) getSystemService(INPUT_METHOD_SERVICE)).showSoftInput(w, 0); } }); }
    @JavascriptInterface public void close(final int added) { ui(new Runnable() { public void run() { if (added > 0) Toast.makeText(getApplicationContext(), added == 1 ? "Task added" : added + " tasks added", Toast.LENGTH_SHORT).show(); finish(); } }); }
    @JavascriptInterface public String status() {
      try { NotificationManager n = (NotificationManager) getSystemService(NOTIFICATION_SERVICE); boolean say = Build.VERSION.SDK_INT < 24 || Boolean.TRUE.equals(NotificationManager.class.getMethod("areNotificationsEnabled").invoke(n)), exact = Build.VERSION.SDK_INT < 31 || Boolean.TRUE.equals(AlarmManager.class.getMethod("canScheduleExactAlarms").invoke(getSystemService(ALARM_SERVICE)));
        Wall.forget(); boolean live = Wall.live(c), fr = "frame".equals(Store.get(c, "wallMode")); return new JSONObject().put("live", live).put("mode", fr ? "frame" : "full").put("day", Day.status(c)).put("pace", Store.get(c, "wallPace")).put("photo", Wall.photo(c).exists()).put("notify", say).put("place", Here.may(c) ? Here.always(c) ? "always" : "yes" : "no").put("exact", exact).put("battery", ((PowerManager) getSystemService(POWER_SERVICE)).isIgnoringBatteryOptimizations(getPackageName())).put("error", Store.get(c, "lastError")).toString(); } catch (Exception e) { return "{}"; }
    }
    @JavascriptInterface public void askNotify() { ui(new Runnable() { public void run() { if (Build.VERSION.SDK_INT >= 33 && checkSelfPermission("android.permission.POST_NOTIFICATIONS") != 0 && !Store.p(c).getBoolean("asked", false)) { Store.p(c).edit().putBoolean("asked", true).apply(); requestPermissions(new String[] {"android.permission.POST_NOTIFICATIONS"}, 12); } else go(new Intent("android.settings.APP_NOTIFICATION_SETTINGS").putExtra("android.provider.extra.APP_PACKAGE", getPackageName())); } }); }
    /** The prayer times go by where the phone is. The rough area is all they need. */
    @JavascriptInterface public void askPlace() { ui(new Runnable() { public void run() { if (Here.may(c)) { Here.look(c); return; } if (Store.p(c).getBoolean("askedPlace", false) && !shouldShowRequestPermissionRationale(Here.ROUGH)) { go(new Intent("android.settings.APPLICATION_DETAILS_SETTINGS", Uri.parse("package:" + getPackageName()))); return; } Store.p(c).edit().putBoolean("askedPlace", true).apply(); requestPermissions(new String[] {Here.ROUGH}, 15); } }); }
    @JavascriptInterface public void askAlways() { ui(new Runnable() { public void run() { if (Build.VERSION.SDK_INT < 29 || Here.always(c)) return; if (Store.p(c).getBoolean("askedAlways", false) && !shouldShowRequestPermissionRationale(Here.ALWAYS)) { go(new Intent("android.settings.APPLICATION_DETAILS_SETTINGS", Uri.parse("package:" + getPackageName()))); return; } Store.p(c).edit().putBoolean("askedAlways", true).apply(); requestPermissions(new String[] {Here.ALWAYS}, 16); } }); }
    @JavascriptInterface public void askBattery() { ui(new Runnable() { public void run() { go(new Intent("android.settings.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS", Uri.parse("package:" + getPackageName()))); } }); }
    @JavascriptInterface public void askExact() { ui(new Runnable() { public void run() { go(new Intent("android.settings.REQUEST_SCHEDULE_EXACT_ALARM", Uri.parse("package:" + getPackageName()))); } }); }
    /** The live simulation: inside the widget's frame, or on the whole screen. Android itself asks before a wallpaper is used. */
    @JavascriptInterface public void live(final String mode) { ui(new Runnable() { public void run() {
      Store.p(c).edit().putString("wallMode", mode).apply(); Wall.forget(); if (Wall.live(c)) { Wall.again(); Widgets.glass(c); return; }
      try { startActivity(Wall.choose(c)); } catch (Exception e) { try { startActivity(new Intent(android.app.WallpaperManager.ACTION_LIVE_WALLPAPER_CHOOSER)); } catch (Exception x) { Toast.makeText(Page.this, "Open your phone's wallpaper settings, then Live wallpapers, and pick Madison", Toast.LENGTH_LONG).show(); } }
    } }); }
    /** Another place for today. */
    @JavascriptInterface public void place() { ui(new Runnable() { public void run() { Wall.tell("window.__sync&&__sync()"); Widgets.paint(c, false, null); Tick.next(c); } }); }
    // ---- today's schedule ----
    @JavascriptInterface public void askCalendar() { ui(new Runnable() { public void run() { if (checkSelfPermission("android.permission.READ_CALENDAR") == 0) { DayWidget.all(c); return; } if (Store.p(c).getBoolean("askedCal", false) && !shouldShowRequestPermissionRationale("android.permission.READ_CALENDAR")) { go(new Intent("android.settings.APPLICATION_DETAILS_SETTINGS", Uri.parse("package:" + getPackageName()))); return; } Store.p(c).edit().putBoolean("askedCal", true).apply(); requestPermissions(new String[] {"android.permission.READ_CALENDAR"}, 14); } }); }
    @JavascriptInterface public void calendar(final String id, final boolean on) { ui(new Runnable() { public void run() { Day.pick(c, id, on); DayWidget.all(c); } }); }
    @JavascriptInterface public void calendarLink(final String u) { Day.link(c, u, new Runnable() { public void run() { DayWidget.all(c); Web.MAIN.post(new Runnable() { public void run() { run_("window.__options&&__options()"); } }); } }); }
    @JavascriptInterface public void pace(final String how) { ui(new Runnable() { public void run() { Store.set(c, "wallPace", how); Wall.again(); } }); }
    @JavascriptInterface public void photo(final boolean on) { ui(new Runnable() { public void run() { if (!on) { Wall.photo(c).delete(); Wall.again(); return; } try { startActivityForResult(new Intent(Intent.ACTION_GET_CONTENT).setType("image/*").addCategory(Intent.CATEGORY_OPENABLE), 13); } catch (Exception e) { Toast.makeText(Page.this, "No app to pick a photo with", Toast.LENGTH_SHORT).show(); } } }); }
    /** Offer a widget to the home screen. */
    @JavascriptInterface public void pin(final String k) { ui(new Runnable() { public void run() {
      Class<?> w_ = "tasks".equals(k) ? TaskWidget.class : "long".equals(k) ? LongWidget.class : "day".equals(k) ? DayWidget.class : ViewWidget.class; boolean ok = false;
      try { ok = Boolean.TRUE.equals(AppWidgetManager.class.getMethod("requestPinAppWidget", ComponentName.class, Bundle.class, android.app.PendingIntent.class).invoke(AppWidgetManager.getInstance(c), new ComponentName(c, w_), null, null)); } catch (Exception e) { Store.note(c, "adding a widget", e); }
      if (!ok) Toast.makeText(Page.this, "Hold an empty spot on your home screen, tap Widgets, and pick Madison", Toast.LENGTH_LONG).show();
    } }); }
  }
}
