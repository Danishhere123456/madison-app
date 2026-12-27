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

/** The live wallpaper: the simulation itself, always running while the home screen is in sight and fast asleep otherwise.
 *  It fills the screen, or it runs only inside the frame of one widget, on the page of that widget; the widget on top is then clear glass with the clocks and the prayers.
 *  While the pages slide the widget shows a still of the same picture, because only the home screen itself can move it perfectly; the live one takes over again the moment everything is at rest. */
public class Wall extends WallpaperService {
  private static final List<En> ALL = new ArrayList<En>(); static final int COMMON = 4; private static long asked = -1; private static boolean was;
  /** Is it the wallpaper of this phone right now? */
  static boolean live(Context c) {
    long n = SystemClock.elapsedRealtime(); if (asked >= 0 && n - asked < 1500) return was; asked = n;
    try { WallpaperInfo i = WallpaperManager.getInstance(c).getWallpaperInfo(); was = i != null && c.getPackageName().equals(i.getPackageName()); } catch (Exception e) { was = false; } return was;
  }
  static void forget() { asked = -1; }
  /** Only inside the widget, not on the whole screen. */
  static boolean framed(Context c) { return "frame".equals(Store.get(c, "wallMode")); }
  // ---- which page is in front ----
  /** Does the home screen say which page is in front? Samsung's own does not; for the others the first swipe tells. */
  static boolean told(Context c) { String s = Store.get(c, "wallPages"); return "told".equals(s) || s == null && !"com.sec.android.app.launcher".equals(launcher(c)); }
  /** It does not, so the finger tells. */
  static boolean blind(Context c) { return !told(c); }
  /** Neither the pages nor the finger can be felt: the picture then simply stays where the widget is. */
  static boolean deaf(Context c) { return "deaf".equals(Store.get(c, "wallPages")); }
  static String launcher(Context c) { try { return c.getPackageManager().resolveActivity(new Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_HOME), android.content.pm.PackageManager.MATCH_DEFAULT_ONLY).activityInfo.packageName; } catch (Exception e) { return ""; } }
  /** Is the phone saving its battery? Then the lake runs calmer too. */
  static boolean saving(Context c) { try { return ((android.os.PowerManager) c.getSystemService(POWER_SERVICE)).isPowerSaveMode(); } catch (Exception e) { return false; } }
  private static boolean felt;
  /** The widget was touched, so its page is the one in front. */
  static void touched(Context c) { if (!felt && !deaf(c) && blind(c)) { Store.set(c, "wallPages", "deaf"); again(); return; } for (En e : ALL) { e.net = 0; if (!e.isPreview() && blind(c)) e.here(); } }
  static void tell(String js) { for (En e : ALL) if (e.web != null) e.web.run(js); }
  static boolean seen() { for (En e : ALL) if (e.seen && !e.isPreview()) return true; return false; }
  static void again() { for (En e : new ArrayList<En>(ALL)) e.build(); }
  /** Which home screen page is in front, counted from 0. */
  static float page() { for (En e : ALL) if (!e.isPreview()) return e.page(); return 0; }

  @Override public Engine onCreateEngine() { return new En(); }

  final class En extends Engine {
    VirtualDisplay display; Presentation win; FrameLayout root, box; Eyes web; int W, H; boolean seen; Rect frame; float at; private long since;
    /** off and step: what the home screen says. pos: the page where the finger has taken us, p the one it settled on. */
    float off, step, pos; int p; private boolean heard, moving, away; private int gest, mute, net, hops; private boolean homed; private float dx, dy, from; private long wide, high; private ValueAnimator glide; private VelocityTracker pace; private BroadcastReceiver keys;
    private final Runnable late = new Runnable() { public void run() { settle(); } }, cover = new Runnable() { public void run() { if (moving && Widgets.has(Wall.this)) hide(true); } };

    @Override public void onCreate(SurfaceHolder h) { super.onCreate(h); setTouchEventsEnabled(true); setOffsetNotificationsEnabled(true); ALL.add(this); if (isPreview()) return; p = Store.p(Wall.this).getInt("wallP", 0); pos = p;
      // pressing Home while already there goes back to the first page
      keys = new BroadcastReceiver() { @Override public void onReceive(Context c, Intent i) { if ("homekey".equals(i.getStringExtra("reason")) && seen && SystemClock.uptimeMillis() - since > 600 && blind(c) && !deaf(c)) { homed = true; hops = 0; go(homePage()); } } };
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
    /** Lay the picture out: over the whole screen, or exactly as large as the widget it belongs to. */
    void build() {
      if (win == null) return; Context c = Wall.this; if (glide != null) glide.cancel(); if (web != null) { root.removeAllViews(); web.end(); web = null; }
      frame = null; int w = W, h = H; JSONObject o = Store.obj(c, "wallFrame"); root.setBackground(paper());
      if (framed(c) && !isPreview()) { if (!o.has("w")) { tell2(); return; } frame = new Rect(o.optInt("x"), o.optInt("y"), o.optInt("x") + o.optInt("w"), o.optInt("y") + o.optInt("h")); at = (float) o.optDouble("page", 0); w = frame.width(); h = frame.height(); }
      web = new Eyes(win.getContext()); web.w.setBackgroundColor(frame != null ? Color.TRANSPARENT : 0xFF1B2350); box = new FrameLayout(win.getContext());
      FrameLayout.LayoutParams q = new FrameLayout.LayoutParams(w, h, Gravity.TOP | Gravity.LEFT); if (frame != null) q.topMargin = frame.top; q.rightMargin = -w; root.addView(box, q);
      if (frame != null) { final float r = Widgets.round(c); box.setOutlineProvider(new ViewOutlineProvider() { @Override public void getOutline(View v, Outline l) { l.setRoundRect(0, 0, v.getWidth(), v.getHeight(), r); } }); box.setClipToOutline(true); }
      box.addView(web.w, new FrameLayout.LayoutParams(w, h, Gravity.TOP | Gravity.LEFT)); away = false; moving = false; place(); if (seen || isPreview()) wake(); web.w.loadUrl(Web.ROOT + "wall.html"); tell2();
    }
    private void tell2() { if (!isPreview()) Web.MAIN.postDelayed(new Runnable() { public void run() { forget(); if (live(App.me)) Widgets.glass(App.me); } }, 600); }
    /** The page in front, counted from 0; between two of them while they slide. */
    float page() { return told(Wall.this) ? step > 0.001f ? off / step : 0 : pos; }
    /** How many pages there are, where the home screen does not say: what the settings say, else four. */
    int pages() { int n = Store.p(Wall.this).getInt("wallN", 0); return Math.max(n > 1 ? n : COMMON, Math.round(at) + 1); }
    private boolean mine() { return frame == null || deaf(Wall.this) || Math.abs(page() - at) < .02f; }
    /** Put the picture where its widget is. */
    void place() {
      if (web == null || web.w == null) return; if (frame == null) { box.setTranslationX(0); return; } float d = deaf(Wall.this) ? 0 : at - page(); box.setTranslationX(frame.left + d * W); if (Math.abs(d) > .995f) hide(true); else if (!moving) hide(false);
    }
    private void hide(boolean on) { int v = on ? View.INVISIBLE : View.VISIBLE; if (box != null && box.getVisibility() != v) box.setVisibility(v); }
    /** The pages begin to slide: the widget's own still goes with them, and the live picture steps back behind it. */
    private void leave() { if (moving || frame == null || deaf(Wall.this)) return; moving = true; if (mine()) { Widgets.still(Wall.this, true); Web.MAIN.removeCallbacks(cover); Web.MAIN.postDelayed(cover, 170); } }
    /** Everything is at rest again. */
    private void settle() {
      moving = false; Web.MAIN.removeCallbacks(cover); if (frame == null) return; boolean m = mine(); place(); if (m != !away) { away = !m; if (web != null) web.run("window.__rest&&__rest(" + away + ")"); }
      if (m) lift(); else Widgets.still(Wall.this, true);
    }
    /** The still may go, but only once the live picture has truly reached the screen again, or there would be a blink. */
    private void lift() {
      if (!Widgets.has(Wall.this)) return; final Runnable up = new Runnable() { boolean did; public void run() { if (did) return; did = true; if (!moving && mine()) Widgets.still(Wall.this, false); } };
      try { android.view.ViewTreeObserver o = root.getViewTreeObserver(); android.view.ViewTreeObserver.class.getMethod("registerFrameCommitCallback", Runnable.class).invoke(o, new Runnable() { int n; public void run() { final Runnable me = this; Web.MAIN.post(new Runnable() { public void run() { if (++n < 2) try { android.view.ViewTreeObserver.class.getMethod("registerFrameCommitCallback", Runnable.class).invoke(root.getViewTreeObserver(), me); root.invalidate(); web.w.invalidate(); } catch (Exception e) { up.run(); } else Web.MAIN.postDelayed(up, 60); } }); } }); root.invalidate(); web.w.invalidate(); Web.MAIN.postDelayed(up, 1600); } catch (Exception e) { Web.MAIN.postDelayed(up, 160); }
    }
    /** Where the Home button leads: learned from the first touch of the widget after it was pressed. Until then, to the page of the widget. */
    private int homePage() { return Store.p(Wall.this).getInt("wallHome", Math.round(at)); }
    /** The widget was touched: this is its page, whatever we thought. */
    void here() { int k = Math.round(at); if (homed) { homed = false; Store.p(Wall.this).edit().putInt("wallHome", k - hops).apply(); } if (glide != null) glide.cancel(); if (p != k || Math.abs(pos - k) > .01f) { p = k; pos = k; Store.p(Wall.this).edit().putInt("wallP", p).apply(); } settle(); }
    /** Slide to a page. The one before the first is the feed some phones keep there. */
    void go(int k) { k = Math.max(Store.p(Wall.this).getBoolean("noFeed", false) ? 0 : -1, Math.min(pages() - 1, k)); if (k != p) { p = k; Store.p(Wall.this).edit().putInt("wallP", p).apply(); }
      if (glide != null) glide.cancel(); if (Math.abs(k - pos) < .0005f) { pos = k; settle(); return; } leave(); final int to = k; glide = ValueAnimator.ofFloat(pos, to); glide.setDuration(330); glide.setInterpolator(new DecelerateInterpolator(1.7f));
      glide.addUpdateListener(new ValueAnimator.AnimatorUpdateListener() { public void onAnimationUpdate(ValueAnimator v) { pos = (Float) v.getAnimatedValue(); place(); } }); glide.addListener(new AnimatorListenerAdapter() { boolean off; @Override public void onAnimationCancel(Animator a) { off = true; } @Override public void onAnimationEnd(Animator a) { if (!off) { pos = to; settle(); } } }); glide.start();
    }
    private void learn(String s) { Store.set(Wall.this, "wallPages", s); }
    @Override public void onOffsetsChanged(float x, float y, float xs, float ys, int px, int py) {
      Context c = Wall.this; if (Store.p(c).getBoolean("testQuiet", false)) return; boolean moved = heard && Math.abs(x - off) > .002f; heard = true; off = x; step = xs; long n = SystemClock.uptimeMillis();
      if (moved && (gest == 1 || n - wide < 1500)) { mute = 0; net = 0; if (!"told".equals(Store.get(c, "wallPages"))) { boolean was = blind(c); learn("told"); if (was && frame != null) { if (glide != null) glide.cancel(); Store.p(c).edit().remove("wallFrame").apply(); build(); Widgets.glass(c); return; } /* now that pages are known, the widget has to be found once more */ } }
      // some say it only when you come back: enough to know where you are
      else if (moved && blind(c) && xs > .01f && xs < .99f) go(Math.round(x / xs));
      if (told(c)) { if (moved) leave(); place(); Web.MAIN.removeCallbacks(late); Web.MAIN.postDelayed(late, 220); }
    }
    @Override public void onVisibilityChanged(boolean v) { seen = v; since = SystemClock.uptimeMillis(); high = 0; if (web == null || web.w == null) return; if (v) wake(); else web.w.onPause(); }
    private void wake() { if (web == null || web.w == null) return; web.w.onResume(); web.w.resumeTimers(); if (blind(Wall.this) && p < 0) { p = 0; pos = 0; } web.run("window.__wake&&__wake(" + saving(Wall.this) + ")"); settle(); }

    // ---- touch: the home screen keeps every gesture, the picture feels it too ----
    @Override public void onTouchEvent(MotionEvent e) {
      super.onTouchEvent(e); if (web == null || web.w == null) return; Context c = Wall.this; int a = e.getActionMasked(); float x = e.getX(), y = e.getY(), slop = 10 * getResources().getDisplayMetrics().density; long n = SystemClock.uptimeMillis(); felt = true; if (deaf(c)) { learn("blind"); settle(); } boolean own = blind(c);
      if (a == MotionEvent.ACTION_DOWN) { dx = x; dy = y; gest = 0; if (own && glide != null) glide.cancel(); from = pos; if (pace != null) pace.recycle(); pace = VelocityTracker.obtain(); pace.addMovement(e); send("d", x, y); }
      else if (a == MotionEvent.ACTION_MOVE) {
        if (pace != null) pace.addMovement(e); if (gest == 0 && Math.hypot(x - dx, y - dy) > slop) { gest = Math.abs(x - dx) > Math.abs(y - dy) ? 1 : 2; if (gest == 1) { dx += Math.signum(x - dx) * Math.min(slop, Math.abs(x - dx)); if (own && n > high) leave(); } }
        if (gest == 1) { wide = n; if (own && n > high) { pos = from - (x - dx) / W; place(); } }
      } else if (a == MotionEvent.ACTION_UP || a == MotionEvent.ACTION_CANCEL) {
        boolean up = a == MotionEvent.ACTION_UP;
        // a busy phone leaves out the steps in between, and a quick flick is then only a beginning and an end
        if (gest == 0 && up && Math.hypot(x - dx, y - dy) > slop) { gest = Math.abs(x - dx) > Math.abs(y - dy) ? 1 : 2; if (gest == 1) { dx += Math.signum(x - dx) * slop; dy = y; if (own && n > high) leave(); } }
        send(up && gest == 0 ? "u" : "c", x, y); float v = 0; if (pace != null) { pace.addMovement(e); pace.computeCurrentVelocity(1000); v = pace.getXVelocity() / getResources().getDisplayMetrics().density; pace.recycle(); pace = null; } float go = x - dx; if (Math.abs(v) < 60 && gest == 1) v = go / getResources().getDisplayMetrics().density / Math.max(16, e.getEventTime() - e.getDownTime()) * 1000;
        if (gest == 2) { if (y - dy < -H * .1f) high = n + 7000; else if (y - dy > H * .06f) high = 0; } // swiped up: the list of apps, whose own pages are not ours
        if (gest == 1 && n <= high) high = n + 4000;
        else if (gest == 1) {
          wide = n; int by = !up ? 0 : Math.abs(go) > W * .4f && v * go >= -200 * Math.abs(go) || Math.abs(v) > 400 && v * go > 0 && Math.abs(go) > slop ? go < 0 ? 1 : -1 : 0; final float was = off;
          if (own) { int was_ = p; go(p + by); hops += p - was_; }
          else if (by != 0) { final int b = by; // it was a real swipe and the home screen kept quiet
            Web.MAIN.postDelayed(new Runnable() { public void run() { if (web == null || Math.abs(off - was) > .002f || "told".equals(Store.get(Wall.this, "wallPages"))) return; net += b; mute |= b > 0 ? 1 : 2; if (mute != 3) return; /* at the last page a swipe onward changes nothing, so only silence in both directions counts */ learn("blind"); int k = Math.max(-1, Math.min(pages() - 1, Math.round(at) + net)); pos = p = k - b; go(k); } }, 420); }
        } else if (own && gest != 1) go(p);
        gest = 0;
      }
    }
    private void send(String k, float x, float y) { if (frame != null && !mine()) return; float d = getResources().getDisplayMetrics().density; web.run("window.__t&&__t('" + k + "'," + (x - box.getTranslationX()) / d + "," + (y - (frame != null ? frame.top : 0)) / d + ")"); }
    @Override public Bundle onCommand(String action, int x, int y, int z, Bundle extras, boolean result) { if ("android.wallpaper.tap".equals(action) && web != null && web.w != null) { float d = getResources().getDisplayMetrics().density, v = y - (frame != null ? frame.top : 0); if (frame == null || v >= 0 && v < frame.height()) web.run("window.__tap&&__tap(" + (x - box.getTranslationX()) / d + "," + v / d + ")"); } return super.onCommand(action, x, y, z, extras, result); }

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
      @JavascriptInterface public String wall() { try { float d = getResources().getDisplayMetrics().density; int wd = Math.round((frame != null ? frame.width() : W) / d), hd = Math.round((frame != null ? frame.height() : H) / d); float[] f = Widgets.fit(wd, frame != null ? hd : Math.max(172, wd), false); return new JSONObject().put("frame", frame != null).put("left", f[4]).put("clear", frame != null ? f[10] : f[10] + 60).put("round", 0).put("saver", saving(c)).put("pace", Store.get(c, "wallPace")).toString(); } catch (Exception e) { return "{}"; } }
      /** A still of what runs here now. The widget keeps it for the moments when the pages slide. */
      @JavascriptInterface public void still(String b64) { try { byte[] b = android.util.Base64.decode(b64, android.util.Base64.DEFAULT); final Bitmap q = android.graphics.BitmapFactory.decodeByteArray(b, 0, b.length); if (q != null && frame != null) { final Bitmap z = com.danish.madison.Engine.round(q, Widgets.round(c) * q.getWidth() / Math.max(1, frame.width())); MAIN.post(new Runnable() { public void run() { Widgets.keep(c, z); } }); } } catch (Throwable e) { Store.note(c, "the still", e); } }
      /** A phone that cannot keep up: leave the finger to the home screen alone, so that nothing ever has to wait for the picture. A tap still counts. */
      @JavascriptInterface public void slow(final boolean on) { MAIN.post(new Runnable() { public void run() { setTouchEventsEnabled(!on || !"told".equals(Store.get(c, "wallPages"))); } }); }
      @JavascriptInterface public void up() { android.util.Log.i("Madison", "the live wallpaper runs"); MAIN.post(new Runnable() { public void run() { settle(); } }); }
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
