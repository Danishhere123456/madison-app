package com.danish.madison;

import android.animation.Animator;
import android.animation.AnimatorListenerAdapter;
import android.animation.ValueAnimator;
import android.app.Presentation;
import android.app.WallpaperInfo;
import android.app.WallpaperManager;
import android.app.WallpaperColors;
import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.content.IntentFilter;
import android.graphics.Bitmap;
import android.graphics.Canvas;
import android.graphics.Color;
import android.graphics.Outline;
import android.graphics.Point;
import android.graphics.Rect;
import android.graphics.drawable.GradientDrawable;
import android.hardware.display.DisplayManager;
import android.hardware.display.VirtualDisplay;
import android.os.Bundle;
import android.os.SystemClock;
import android.service.wallpaper.WallpaperService;
import android.view.Gravity;
import android.view.MotionEvent;
import android.view.SurfaceHolder;
import android.view.VelocityTracker;
import android.view.View;
import android.view.ViewOutlineProvider;
import android.view.WindowManager;
import android.view.animation.DecelerateInterpolator;
import android.webkit.JavascriptInterface;
import android.widget.FrameLayout;
import java.util.ArrayList;
import java.util.List;
import org.json.JSONArray;
import org.json.JSONObject;

/** The live wallpaper: the simulation itself, always running while the home screen is in sight and fast asleep otherwise. It is two screens wide and slides along with the pages.
 *  It fills the screen, or it runs only inside the frame of a widget; the widgets on top are then clear glass with the clocks, the prayers and the tasks. */
public class Wall extends WallpaperService {
  private static final List<En> ALL = new ArrayList<En>(); static final int COMMON = 4, CITY = 1030; /* the city's picture has this many points for each of its units */ static final float SHARP = 2.7f; private static long asked = -1; private static boolean was;
  /** Is it the wallpaper of this phone right now? */
  static boolean live(Context c) {
    long n = SystemClock.elapsedRealtime(); if (asked >= 0 && n - asked < 1500) return was; asked = n;
    try { WallpaperInfo i = WallpaperManager.getInstance(c).getWallpaperInfo(); was = i != null && c.getPackageName().equals(i.getPackageName()); } catch (Exception e) { was = false; } return was;
  }
  static void forget() { asked = -1; }
  /** Only inside the widget, not on the whole screen. */
  static boolean framed(Context c) { return "frame".equals(Store.get(c, "wallMode")); }
  // ---- how it follows you across the pages ----
  /** auto: with the pages, or with the finger where the home screen keeps its pages to itself. finger: always with the finger. drift: slowly by itself. */
  static String how(Context c) { String h = Store.get(c, "wallMove"); return h == null ? "auto" : h; }
  /** Does the home screen say which page is in front? Samsung's own does not; for the others the first swipe tells. */
  static boolean told(Context c) { String s = Store.get(c, "wallPages"); return "told".equals(s) || s == null && !"com.sec.android.app.launcher".equals(launcher(c)); }
  static boolean blind(Context c) { return "finger".equals(how(c)) || !told(c); }
  static boolean drifting(Context c) { return "drift".equals(how(c)) || "deaf".equals(Store.get(c, "wallPages")) && "auto".equals(how(c)); }
  static String launcher(Context c) { try { return c.getPackageManager().resolveActivity(new Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_HOME), android.content.pm.PackageManager.MATCH_DEFAULT_ONLY).activityInfo.packageName; } catch (Exception e) { return ""; } }
  /** Is the phone saving its battery? Then the lake runs calmer too. */
  static boolean saving(Context c) { try { return ((android.os.PowerManager) c.getSystemService(POWER_SERVICE)).isPowerSaveMode(); } catch (Exception e) { return false; } }
  private static boolean felt;
  /** A clear widget was touched, so its page is the one in front. */
  static void touched(Context c, boolean right, boolean left) { if (!felt && "auto".equals(how(c)) && !"deaf".equals(Store.get(c, "wallPages")) && blind(c)) { Store.set(c, "wallPages", "deaf"); again(); return; } for (En e : ALL) if (!e.isPreview() && blind(c) && !drifting(c) && e.pages() == 2 && (left || right)) e.go(right ? 1 : 0); }
  static void tell(String js) { for (En e : ALL) if (e.web != null) e.web.run(js); }
  static boolean seen() { for (En e : ALL) if (e.seen && !e.isPreview()) return true; return false; }
  static void again() { for (En e : new ArrayList<En>(ALL)) e.build(); }
  /** Which home screen page is in front, counted from 0. */
  static float page() { for (En e : ALL) if (!e.isPreview()) return e.page(); return 0; }

  @Override public Engine onCreateEngine() { return new En(); }

  final class En extends Engine {
    VirtualDisplay display; Presentation win; FrameLayout root, box; Eyes web; int W, H; boolean seen, band; float q = 2; Rect frame; float at; private long since; private final Runnable late = new Runnable() { public void run() { free = false; sight(); } }; private boolean free;
    /** off and step: what the home screen says. own: where the finger, or the slow drift, has taken the view, from 0 to 1. at page p. */
    float off, step, own; int p; private boolean heard, changed; private int gest, mute; private float dx, dy, from; private long wide, high; private ValueAnimator glide; private VelocityTracker pace; private BroadcastReceiver keys;

    @Override public void onCreate(SurfaceHolder h) { super.onCreate(h); setTouchEventsEnabled(true); setOffsetNotificationsEnabled(true); ALL.add(this); if (isPreview()) return; p = Math.max(0, Store.p(Wall.this).getInt("wallP", 0)); own = share(p);
      // pressing Home while already there goes back to the first page
      keys = new BroadcastReceiver() { @Override public void onReceive(Context c, Intent i) { if ("homekey".equals(i.getStringExtra("reason")) && seen && SystemClock.uptimeMillis() - since > 600 && blind(c) && !drifting(c)) go(0); } };
      try { IntentFilter f = new IntentFilter("android.intent.action.CLOSE_SYSTEM_DIALOGS"); if (android.os.Build.VERSION.SDK_INT >= 33) Context.class.getMethod("registerReceiver", BroadcastReceiver.class, IntentFilter.class, int.class).invoke(Wall.this, keys, f, 2); else registerReceiver(keys, f); } catch (Exception e) { keys = null; }
    }
    @Override public void onSurfaceChanged(SurfaceHolder h, int format, int w, int hh) {
      super.onSurfaceChanged(h, format, w, hh); if (w < 2 || hh < 2) return; boolean same = w == W && hh == H; W = w; H = hh;
      try {
        int dpi = getResources().getDisplayMetrics().densityDpi;
        if (display == null) display = ((DisplayManager) getSystemService(DISPLAY_SERVICE)).createVirtualDisplay("Madison", w, hh, dpi, h.getSurface(), 0); else { display.resize(w, hh, dpi); display.setSurface(h.getSurface()); }
        if (win == null) open(); else if (!same) build();
      } catch (Throwable e) { Store.note(Wall.this, "the live wallpaper", e); plain(h); }
    }
    @Override public void onSurfaceDestroyed(SurfaceHolder h) { super.onSurfaceDestroyed(h); if (display != null) try { display.setSurface(null); } catch (Exception e) { /* it is going away */ } }
    @Override public void onDestroy() {
      ALL.remove(this); if (keys != null) try { unregisterReceiver(keys); } catch (Exception e) { /* already gone */ } shut(); super.onDestroy(); if (display != null) { display.release(); display = null; }
      if (!isPreview()) Web.MAIN.postDelayed(new Runnable() { public void run() { forget(); if (!live(App.me)) Widgets.paint(App.me, false, null); } }, 700);
    }
    private void open() {
      win = new Presentation(Wall.this, display.getDisplay(), R.style.Wall); android.view.Window q = win.getWindow(); q.addFlags(WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE | WindowManager.LayoutParams.FLAG_NOT_TOUCHABLE | WindowManager.LayoutParams.FLAG_HARDWARE_ACCELERATED | WindowManager.LayoutParams.FLAG_LAYOUT_NO_LIMITS | WindowManager.LayoutParams.FLAG_LAYOUT_IN_SCREEN);
      root = new FrameLayout(win.getContext()); win.setContentView(root); win.show(); build();
    }
    private void shut() { if (glide != null) glide.cancel(); if (web != null) { root.removeAllViews(); web.end(); web = null; } if (win != null) try { win.dismiss(); } catch (Exception e) { /* already closed */ } win = null; }
    /** Lay the picture out. On the whole screen it is two screens wide. In a widget it is one long scene behind both pages, or, where the pages are unknown or the widget is on one page only, a window that looks out over it. */
    void build() {
      if (win == null) return; Context c = Wall.this; if (glide != null) glide.cancel(); if (web != null) { root.removeAllViews(); web.end(); web = null; }
      frame = null; band = false; int w = W < H ? W * 2 : (int) (W * 1.6f), h = H; JSONObject o = Store.obj(c, "wallFrame"); root.setBackground(paper());
      if (framed(c) && !isPreview()) { if (!o.has("w")) { tell2(); return; } frame = new Rect(o.optInt("x"), o.optInt("y"), o.optInt("x") + o.optInt("w"), o.optInt("y") + o.optInt("h")); at = (float) o.optDouble("page", 0); w = W + frame.width(); h = frame.height(); band = o.optBoolean("two") && !blind(c) && !drifting(c); }
      // how large the city is: as tall as the frame has room for, and never larger than its picture is sharp. The scene is then as wide as the whole city, so that swiping shows all of it.
      float den = c.getResources().getDisplayMetrics().density; q = Math.min(SHARP, Math.max(.62f, Math.min(1.25f, h / den * .0027f)) * den); if (!band) w = Math.max(w, (int) Math.ceil(CITY * q)); else q = Math.min(q, w / (float) CITY);
      web = new Eyes(win.getContext()); web.w.setBackgroundColor(frame != null ? Color.TRANSPARENT : 0xFF1B2350); box = new FrameLayout(win.getContext());
      FrameLayout.LayoutParams q = new FrameLayout.LayoutParams(frame == null || band ? w : frame.width(), h, Gravity.TOP | Gravity.LEFT); if (frame != null) q.topMargin = frame.top; q.rightMargin = -w; root.addView(box, q);
      if (frame != null && !band) { final float r = Widgets.round(c); box.setOutlineProvider(new ViewOutlineProvider() { @Override public void getOutline(View v, Outline l) { l.setRoundRect(0, 0, v.getWidth(), v.getHeight(), r); } }); box.setClipToOutline(true); }
      FrameLayout.LayoutParams k = new FrameLayout.LayoutParams(w, h, Gravity.TOP | Gravity.LEFT); k.rightMargin = -w; box.addView(web.w, k);
      if (!drifting(c)) own = share(p); place(); if (seen || isPreview()) wake(); web.w.loadUrl(Web.ROOT + "wall.html"); tell2();
    }
    private void tell2() { if (!isPreview()) Web.MAIN.postDelayed(new Runnable() { public void run() { forget(); if (live(App.me)) Widgets.glass(App.me); } }, 600); }
    float page() { return step > 0.001f ? off / step : 0; }
    /** How many pages there are: what the settings say, else what the home screen says, else two for the two halves and four for the rest. */
    int pages() { int n = Store.p(Wall.this).getInt("wallN", 0); if (n > 1) return n; if (told(Wall.this) && step > .01f && step < .99f) return Math.min(9, Math.round(1 / step) + 1); return framed(Wall.this) && Widgets.two(Wall.this) ? 2 : COMMON; }
    private float share(int k) { return Math.max(0, Math.min(1, k / (float) (pages() - 1))); }
    /** How far across the city the view is, from 0 to 1. */
    private float across() { return drifting(Wall.this) || blind(Wall.this) ? own : off; }
    /** Move the view. The whole scene is already painted, so sliding it costs almost nothing. */
    void place() {
      if (web == null || web.w == null) return; int w = web.w.getLayoutParams().width; float f = across();
      if (frame == null) { box.setTranslationX(0); web.w.setTranslationX(-f * (w - W)); }
      else if (band) box.setTranslationX(frame.left + (at - page()) * W);
      else { box.setTranslationX(frame.left + (blind(Wall.this) || drifting(Wall.this) ? 0 : (at - page()) * W)); web.w.setTranslationX(-f * (w - frame.width())); }
    }
    private float left() { return box.getTranslationX() + web.w.getTranslationX(); }
    /** Tell the page which part of it is in sight, so that words stay readable. */
    private void sight() { if (web == null || web.w == null) return; float d = getResources().getDisplayMetrics().density, a = frame == null ? -left() : band ? Math.max(0, -left()) : -web.w.getTranslationX(); web.run("window.__see&&__see(" + a / d + "," + (a + (frame == null ? W : frame.width())) / d + "," + across() + "," + drifting(Wall.this) + ")"); }
    /** About to move: have all of it painted, not only the part in sight. */
    private void widen() { if (!free && web != null) { free = true; web.run("window.__full&&__full()"); } }
    /** Glide to a page. */
    void go(int k) { k = Math.max(0, Math.min(pages() - 1, k)); if (k != p) { p = k; Store.p(Wall.this).edit().putInt("wallP", p).apply(); } slide(share(p), 340); }
    private void slide(float to, int ms) {
      if (glide != null) glide.cancel(); if (Math.abs(to - own) < .0005f) { own = to; place(); free = false; sight(); return; } widen(); glide = ValueAnimator.ofFloat(own, to); glide.setDuration(ms); glide.setInterpolator(new DecelerateInterpolator(1.7f));
      glide.addUpdateListener(new ValueAnimator.AnimatorUpdateListener() { public void onAnimationUpdate(ValueAnimator v) { own = (Float) v.getAnimatedValue(); place(); } }); glide.addListener(new AnimatorListenerAdapter() { @Override public void onAnimationEnd(Animator a) { free = false; sight(); } }); glide.start();
    }
    /** To one end of the city and back, slowly, for as long as the home screen is in sight. */
    private void drift() {
      if (glide != null) glide.cancel(); if (!drifting(Wall.this) || web == null) return; glide = ValueAnimator.ofFloat(0, 1); glide.setDuration(80000); glide.setRepeatCount(ValueAnimator.INFINITE); glide.setInterpolator(null); final double b = Math.acos(1 - 2 * Math.max(0, Math.min(1, own)));
      glide.addUpdateListener(new ValueAnimator.AnimatorUpdateListener() { public void onAnimationUpdate(ValueAnimator v) { own = (float) (.5 - .5 * Math.cos(b + 2 * Math.PI * (Float) v.getAnimatedValue())); place(); } }); glide.start();
    }
    private void learn(String s) { Store.set(Wall.this, "wallPages", s); }
    @Override public void onOffsetsChanged(float x, float y, float xs, float ys, int px, int py) {
      Context c = Wall.this; if ("finger".equals(how(c)) || Store.p(c).getBoolean("testQuiet", false)) return; boolean moved = heard && Math.abs(x - off) > .002f; heard = true; off = x; step = xs; long n = SystemClock.uptimeMillis();
      if (moved && (gest == 1 || n - wide < 1500)) { changed = true; mute = 0; if (!"told".equals(Store.get(c, "wallPages"))) { boolean was = blind(c) || drifting(c); learn("told"); if (was) { if (glide != null) glide.cancel(); if (frame != null) { Store.p(c).edit().remove("wallFrame").apply(); build(); Widgets.paint(c, false, null); return; } } /* now that pages are known, the widget has to be found once more */ } }
      // some say it only when you come back: enough to know where you are
      else if (moved && blind(c) && !drifting(c) && xs > .01f && xs < .99f) go(Math.round(x / xs));
      if (moved) widen(); place(); Web.MAIN.removeCallbacks(late); Web.MAIN.postDelayed(late, 260);
    }
    @Override public void onVisibilityChanged(boolean v) { seen = v; since = SystemClock.uptimeMillis(); high = 0; if (web == null || web.w == null) return; if (v) wake(); else { if (drifting(Wall.this) && glide != null) glide.cancel(); web.w.onPause(); } }
    private void wake() { if (web == null || web.w == null) return; web.w.onResume(); web.w.resumeTimers(); web.run("window.__wake&&__wake(" + saving(Wall.this) + ")"); drift(); sight(); }

    // ---- touch: the home screen keeps every gesture, the picture feels it too ----
    @Override public void onTouchEvent(MotionEvent e) {
      super.onTouchEvent(e); if (web == null || web.w == null) return; Context c = Wall.this; int a = e.getActionMasked(); float x = e.getX(), y = e.getY(), slop = 10 * getResources().getDisplayMetrics().density; long n = SystemClock.uptimeMillis(); felt = true; boolean mine = blind(c) && !drifting(c);
      if (a == MotionEvent.ACTION_DOWN) { dx = x; dy = y; gest = 0; changed = false; if (mine && glide != null) glide.cancel(); from = own; if (pace != null) pace.recycle(); pace = VelocityTracker.obtain(); pace.addMovement(e); send("d", x, y); }
      else if (a == MotionEvent.ACTION_MOVE) {
        if (pace != null) pace.addMovement(e); if (gest == 0 && Math.hypot(x - dx, y - dy) > slop) { gest = Math.abs(x - dx) > Math.abs(y - dy) ? 1 : 2; if (gest == 1) { dx = x; dy = y; widen(); } }
        if (gest == 1) { wide = n; if (mine && n > high) { own = Math.max(0, Math.min(1, from - (x - dx) / W / (pages() - 1))); place(); } }
      } else if (a == MotionEvent.ACTION_UP || a == MotionEvent.ACTION_CANCEL) {
        boolean up = a == MotionEvent.ACTION_UP; send(up && gest == 0 ? "u" : "c", x, y); float v = 0; if (pace != null) { pace.addMovement(e); pace.computeCurrentVelocity(1000); v = pace.getXVelocity() / getResources().getDisplayMetrics().density; pace.recycle(); pace = null; } float go = x - dx;
        if (gest == 2) { if (y - dy < -H * .1f) high = n + 7000; else if (y - dy > H * .06f) high = 0; } // swiped up: the list of apps, whose own pages are not ours
        if (gest == 1 && n <= high) high = n + 4000;
        else if (gest == 1 && !drifting(c)) {
          wide = n; int by = !up ? 0 : Math.abs(go) > W * .4f && v * go >= -200 * Math.abs(go) || Math.abs(v) > 400 && v * go > 0 && Math.abs(go) > slop ? go < 0 ? 1 : -1 : 0;
          if (mine) go(p + by);
          else if (by != 0 && !changed && "auto".equals(how(c))) { final int b = by; // it was a real swipe and the home screen kept quiet
            Web.MAIN.postDelayed(new Runnable() { public void run() { if (changed || web == null) return; mute |= b > 0 ? 1 : 2; if (mute != 3) return; /* at the last page a swipe onward changes nothing, so only silence in both directions counts */ learn("blind"); if (frame != null && band) build(); go(p + b); } }, 260); }
        } else if (mine && gest != 1) go(p);
        gest = 0;
      }
    }
    private void send(String k, float x, float y) { float d = getResources().getDisplayMetrics().density; web.run("window.__t&&__t('" + k + "'," + (x - left()) / d + "," + (y - (frame != null ? frame.top : 0)) / d + ")"); }
    @Override public Bundle onCommand(String action, int x, int y, int z, Bundle extras, boolean result) { if ("android.wallpaper.tap".equals(action) && web != null && web.w != null) { float d = getResources().getDisplayMetrics().density, v = y - (frame != null ? frame.top : 0); if (frame == null || v >= 0 && v < frame.height()) web.run("window.__tap&&__tap(" + (x - left()) / d + "," + v / d + ")"); } return super.onCommand(action, x, y, z, extras, result); }

    // ---- colours ----
    /** What lies around the widget's frame: the calm colours of the sky and the ground now, without a picture. */
    private android.graphics.drawable.Drawable paper() {
      if (framed(Wall.this)) { java.io.File f = photo(Wall.this); if (f.exists()) try { Bitmap b = android.graphics.BitmapFactory.decodeFile(f.getPath()); if (b != null) { android.graphics.drawable.BitmapDrawable q = new android.graphics.drawable.BitmapDrawable(getResources(), b); q.setGravity(Gravity.FILL); return q; } } catch (Throwable e) { /* the plain colours then */ } int[] c = tones(); return new GradientDrawable(GradientDrawable.Orientation.TOP_BOTTOM, new int[] {dim(c[0], .82f), dim(c[1], .74f)}); }
      return new GradientDrawable(GradientDrawable.Orientation.TOP_BOTTOM, tones());
    }
    private int dim(int c, float f) { return Color.rgb((int) (Color.red(c) * f), (int) (Color.green(c) * f), (int) (Color.blue(c) * f)); }
    private int[] tones() { try { JSONArray a = new JSONArray(Store.get(Wall.this, "wallTones")); int[] c = new int[a.length()]; for (int i = 0; i < c.length; i++) { JSONArray q = a.getJSONArray(i); c[i] = Color.rgb(q.getInt(0), q.getInt(1), q.getInt(2)); } if (c.length > 1) return c; } catch (Exception e) { /* nothing painted yet */ } return new int[] {0xFF161D45, 0xFF2B3269, 0xFF223E30}; }
    /** Android tints its buttons and icon labels after the wallpaper. */
    public WallpaperColors onComputeColors() { try { Bitmap b = Bitmap.createBitmap(24, 48, Bitmap.Config.ARGB_8888); android.graphics.drawable.Drawable g = paper(); g.setBounds(0, 0, 24, 48); g.draw(new Canvas(b)); return WallpaperColors.fromBitmap(b); } catch (Throwable e) { return null; } }
    private void colours() { try { Engine.class.getMethod("notifyColorsChanged").invoke(this); } catch (Throwable e) { /* from Android 8.1 */ } if (frame != null && root != null) root.setBackground(paper()); }
    private void plain(SurfaceHolder h) { try { Canvas c = h.lockCanvas(); android.graphics.drawable.Drawable g = paper(); g.setBounds(0, 0, W, H); g.draw(c); h.unlockCanvasAndPost(c); } catch (Throwable e) { /* nothing more to do */ } }

    /** The page the simulation runs in. */
    final class Eyes extends Web {
      Eyes(Context view) { super(Wall.this, view); }
      @Override void lost() { MAIN.post(new Runnable() { public void run() { if (web == Eyes.this) build(); } }); }
      @JavascriptInterface public String wall() { try { float d = getResources().getDisplayMetrics().density; int wd = Math.round((frame != null ? frame.width() : W) / d), hd = Math.round((frame != null ? frame.height() : H) / d); float[] f = Widgets.fit(wd, frame != null ? hd : 172, frame == null || Widgets.two(c)); return new JSONObject().put("pano", true).put("band", frame != null).put("screen", W / d).put("q", q).put("wide", frame != null ? frame.width() / d : W / d).put("left", f[4]).put("clear", f[10]).put("round", band ? Widgets.round(c) / d : 0).put("clearBg", frame != null).put("saver", saving(c)).put("pace", Store.get(c, "wallPace")).toString(); } catch (Exception e) { return "{\"pano\":true}"; } }
      /** A phone that cannot keep up: leave the finger to the home screen alone, so that nothing ever has to wait for the picture. A tap still counts. */
      @JavascriptInterface public void slow(final boolean on) { MAIN.post(new Runnable() { public void run() { setTouchEventsEnabled(!on || blind(c)); } }); }
      @JavascriptInterface public void up() { android.util.Log.i("Madison", "the live wallpaper runs"); MAIN.post(new Runnable() { public void run() { sight(); } }); }
      @JavascriptInterface public void look(final String ink, final String tones, final String temps) { MAIN.post(new Runnable() { public void run() {
        String t = ink + tones + temps; if (t.equals(Store.get(c, "wallLook"))) return; Store.p(c).edit().putString("wallLook", t).putString("wallTones", tones).putString("wallInk", ink).putString("wallTemps", temps).apply(); colours(); if (!isPreview() && live(c)) Widgets.glass(c);
      } }); }
      /** The live page has fresh weather and prayer times: nobody else has to ask for them. */
      @JavascriptInterface public void changed(String k) { if (!"live".equals(k)) return; Widgets.lastFresh = System.currentTimeMillis(); MAIN.post(new Runnable() { public void run() { Pray.plan(c); Widgets.overlays(c); } }); }
      @JavascriptInterface public void haptic(String k) {}
    }
  }

  static java.io.File photo(Context c) { return new java.io.File(c.getFilesDir(), "paper.jpg"); }
  /** A photo of your own to go around the widget: cut to the screen's shape and kept inside the app. */
  static void photo(final Context c, final android.net.Uri u) {
    Web.NET.execute(new Runnable() { public void run() { try {
      Point s = Widgets.screen(c); android.graphics.BitmapFactory.Options o = new android.graphics.BitmapFactory.Options(); o.inJustDecodeBounds = true; java.io.InputStream i = c.getContentResolver().openInputStream(u); android.graphics.BitmapFactory.decodeStream(i, null, o); i.close(); int k = 1; while (o.outWidth / (k * 2) >= s.x && o.outHeight / (k * 2) >= s.y) k *= 2; o = new android.graphics.BitmapFactory.Options(); o.inSampleSize = k; i = c.getContentResolver().openInputStream(u); Bitmap b = android.graphics.BitmapFactory.decodeStream(i, null, o); i.close();
      float z = Math.max(s.x / (float) b.getWidth(), s.y / (float) b.getHeight()); Bitmap q = Bitmap.createBitmap(s.x, s.y, Bitmap.Config.ARGB_8888); android.graphics.Matrix m = new android.graphics.Matrix(); m.setScale(z, z); m.postTranslate((s.x - b.getWidth() * z) / 2, (s.y - b.getHeight() * z) / 2); new Canvas(q).drawBitmap(b, m, new android.graphics.Paint(android.graphics.Paint.FILTER_BITMAP_FLAG));
      java.io.FileOutputStream f = new java.io.FileOutputStream(photo(c)); q.compress(Bitmap.CompressFormat.JPEG, 93, f); f.close(); Web.MAIN.post(new Runnable() { public void run() { again(); } });
    } catch (Throwable e) { Store.note(c, "your photo", e); } } });
  }
  /** The page where Android shows a live wallpaper and asks whether to use it. */
  static Intent choose(Context c) { return new Intent(WallpaperManager.ACTION_CHANGE_LIVE_WALLPAPER).putExtra(WallpaperManager.EXTRA_LIVE_WALLPAPER_COMPONENT, new android.content.ComponentName(c, Wall.class)); }
}
