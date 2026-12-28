package com.danish.madison;

import android.app.Presentation;
import android.app.WallpaperColors;
import android.app.WallpaperInfo;
import android.app.WallpaperManager;
import android.content.Context;
import android.content.Intent;
import android.graphics.Bitmap;
import android.graphics.Canvas;
import android.graphics.Color;
import android.graphics.PixelFormat;
import android.graphics.Point;
import android.graphics.Rect;
import android.graphics.drawable.GradientDrawable;
import android.hardware.display.DisplayManager;
import android.hardware.display.VirtualDisplay;
import android.media.Image;
import android.media.ImageReader;
import android.os.Bundle;
import android.os.Handler;
import android.os.HandlerThread;
import android.os.SystemClock;
import android.service.wallpaper.WallpaperService;
import android.view.Gravity;
import android.view.MotionEvent;
import android.view.SurfaceHolder;
import android.view.WindowManager;
import android.webkit.JavascriptInterface;
import android.widget.FrameLayout;
import java.util.ArrayList;
import java.util.List;
import org.json.JSONArray;
import org.json.JSONObject;

/** The live scene. Android runs it as the wallpaper, because only a wallpaper is told when the home screen is in sight; the rest of the time it is fast asleep.
 *  On the whole screen it is drawn behind everything. In the widget it is a film: the scene plays unseen, and every picture of it goes into the widget itself. The widget is then one solid thing
 *  that the home screen moves, hides and shows with its page, and behind it lie only calm colours or a photo of your own. Nothing has to know which page is in front. */
public class Wall extends WallpaperService {
  private static final List<En> ALL = new ArrayList<En>(); private static long asked = -1; private static boolean was;
  /** Is it the wallpaper of this phone right now? */
  static boolean live(Context c) {
    long n = SystemClock.elapsedRealtime(); if (asked >= 0 && n - asked < 1500) return was; asked = n;
    try { WallpaperInfo i = WallpaperManager.getInstance(c).getWallpaperInfo(); was = i != null && c.getPackageName().equals(i.getPackageName()); } catch (Exception e) { was = false; } return was;
  }
  static void forget() { asked = -1; }
  /** Only inside the widget, not on the whole screen. */
  static boolean framed(Context c) { return "frame".equals(Store.get(c, "wallMode")); }
  /** Is the phone saving its battery? Then the lake runs calmer too. */
  static boolean saving(Context c) { try { return ((android.os.PowerManager) c.getSystemService(POWER_SERVICE)).isPowerSaveMode(); } catch (Exception e) { return false; } }
  static void tell(String js) { for (En e : ALL) { if (e.web != null) e.web.run(js); if (e.film != null && e.film.web != null) e.film.web.run(js); } }
  static boolean seen() { for (En e : ALL) if (e.seen && !e.isPreview()) return true; return false; }
  static void again() { for (En e : new ArrayList<En>(ALL)) e.build(); }
  /** A widget came, went or changed its size: does the film still fit? */
  static void fit() { for (En e : new ArrayList<En>(ALL)) if (!e.isPreview() && e.win != null && framed(e.me())) { int[] q = Widgets.stage(e.me()); if (q == null ? e.film != null : e.film == null || e.film.id != q[0] || Math.abs(e.film.w - q[1]) > 2 || Math.abs(e.film.h - q[2]) > 2) e.build(); } }
  /** The widget was touched. r: where on the screen it is; gx, gy: which part was hit, where the finger itself cannot be felt. */
  static void touched(Context c, int id, Rect r, float gx, float gy) { touched(c, id, r, gx, gy, true); }
  private static void touched(final Context c, final int id, final Rect r, final float gx, final float gy, boolean first) {
    for (En e : ALL) if (!e.isPreview() && e.film != null && e.film.id == id) {
      if (gx >= 0) { e.film.tap(gx, gy); return; } if (r == null) return; long ago = SystemClock.uptimeMillis() - e.tAt; if (Store.p(c).getBoolean("test", false)) android.util.Log.i("Madison", "film: touched, " + r + " finger " + e.tx + "," + e.ty + " " + ago + " ms ago");
      if (ago < 2500) { if (r.width() > 60 && r.contains((int) e.tx, (int) e.ty)) { e.film.tap((e.tx - r.left) / r.width(), (e.ty - r.top) / r.height()); Widgets.exact(c, id, r); } }
      // on a busy phone the finger itself is sometimes reported a little later than what it did
      else if (first) Web.MAIN.postDelayed(new Runnable() { public void run() { touched(c, id, r, gx, gy, false); } }, 350); else { Store.p(c).edit().putBoolean("deaf", true).apply(); Widgets.glass(c); } return;
    }
  }

  @Override public Engine onCreateEngine() { return new En(); }

  final class En extends Engine {
    VirtualDisplay display; Presentation win; FrameLayout root; Eyes web; Film film; int W, H; boolean seen; float tx, ty; long tAt; private float dx, dy; private boolean slides, locked;
    Context me() { return Wall.this; }
    /** On the lock screen there is no widget to play in, so the film waits until the phone is open. */
    private final Runnable guard = new Runnable() { public void run() { Web.MAIN.removeCallbacks(this); if (!seen || film == null) return; boolean l = false; try { l = ((android.app.KeyguardManager) getSystemService(KEYGUARD_SERVICE)).isKeyguardLocked(); } catch (Exception e) { /* then it is open */ } if (l != locked) { locked = l; film.doze(l); } Web.MAIN.postDelayed(this, locked ? 300 : 2500); } };
    private final Runnable rest = new Runnable() { public void run() { slides = false; if (film != null) film.hold(locked); } }, minute = new Runnable() { public void run() { Web.MAIN.removeCallbacks(this); if (!seen || isPreview()) return; Widgets.minute(Wall.this); Web.MAIN.postDelayed(this, 60050 - System.currentTimeMillis() % 60000); } };

    @Override public void onCreate(SurfaceHolder h) { super.onCreate(h); setTouchEventsEnabled(true); setOffsetNotificationsEnabled(false); ALL.add(this); }
    @Override public void onSurfaceChanged(SurfaceHolder h, int format, int w, int hh) {
      super.onSurfaceChanged(h, format, w, hh); if (w < 2 || hh < 2) return; boolean same = w == W && hh == H; W = w; H = hh;
      try {
        int dpi = getResources().getDisplayMetrics().densityDpi;
        if (display == null) display = ((DisplayManager) getSystemService(DISPLAY_SERVICE)).createVirtualDisplay("Madison", w, hh, dpi, h.getSurface(), 0); else { display.resize(w, hh, dpi); display.setSurface(h.getSurface()); }
        if (win == null) { win = stage(display); root = new FrameLayout(win.getContext()); win.setContentView(root); win.show(); build(); } else if (!same && film == null) build();
      } catch (Throwable e) { Store.note(Wall.this, "the live wallpaper", e); plain(h); }
    }
    @Override public void onSurfaceDestroyed(SurfaceHolder h) { super.onSurfaceDestroyed(h); if (display != null) try { display.setSurface(null); } catch (Exception e) { /* it is going away */ } }
    @Override public void onDestroy() {
      ALL.remove(this); shut(); super.onDestroy(); if (display != null) { display.release(); display = null; }
      if (!isPreview()) Web.MAIN.postDelayed(new Runnable() { public void run() { forget(); if (!live(App.me)) Widgets.paint(App.me, false, null); } }, 700);
    }
    private Presentation stage(VirtualDisplay d) { Presentation p = new Presentation(Wall.this, d.getDisplay(), R.style.Wall); p.getWindow().addFlags(WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE | WindowManager.LayoutParams.FLAG_NOT_TOUCHABLE | WindowManager.LayoutParams.FLAG_HARDWARE_ACCELERATED | WindowManager.LayoutParams.FLAG_LAYOUT_NO_LIMITS | WindowManager.LayoutParams.FLAG_LAYOUT_IN_SCREEN); return p; }
    private void shut() { Web.MAIN.removeCallbacks(minute); Web.MAIN.removeCallbacks(guard); if (film != null) { film.end(); film = null; } if (web != null) { root.removeAllViews(); web.end(); web = null; } if (win != null) try { win.dismiss(); } catch (Exception e) { /* already closed */ } win = null; }
    /** Set the scene: over the whole screen, or as the film for the widget. */
    void build() {
      if (win == null) return; Context c = Wall.this; if (web != null) { root.removeAllViews(); web.end(); web = null; } if (film != null) { film.end(); film = null; } root.setBackground(paper());
      if (framed(c) && !isPreview()) { int[] q = Widgets.stage(c); if (q != null) try { film = new Film(q[0], q[1], q[2]); } catch (Throwable e) { Store.note(c, "the film for the widget", e); film = null; } }
      else { web = new Eyes(win.getContext(), W, H, false); web.w.setBackgroundColor(0xFF1B2350); root.addView(web.w, new FrameLayout.LayoutParams(W, H, Gravity.TOP | Gravity.LEFT)); web.w.loadUrl(Web.ROOT + "wall.html"); }
      if (seen || isPreview()) wake(); if (!isPreview()) Web.MAIN.postDelayed(new Runnable() { public void run() { forget(); if (live(App.me)) Widgets.glass(App.me); } }, 600);
    }
    @Override public void onVisibilityChanged(boolean v) { seen = v; if (v) wake(); else { if (web != null && web.w != null) web.w.onPause(); if (film != null) film.sleep(); } }
    private void wake() { String js = "window.__wake&&__wake(" + saving(Wall.this) + ")"; slides = false; if (web != null && web.w != null) { web.w.onResume(); web.w.resumeTimers(); web.run(js); } if (film != null && film.web != null && film.web.w != null) { film.wake(); film.web.w.onResume(); film.web.w.resumeTimers(); film.web.run(js); } if (seen) { minute.run(); locked = false; guard.run(); if (!isPreview()) Here.now_and_then(Wall.this); } }

    // ---- touch: the home screen keeps every gesture, the picture feels it too ----
    @Override public void onTouchEvent(MotionEvent e) {
      super.onTouchEvent(e); int a = e.getActionMasked(); float x = e.getX(), y = e.getY(), d = getResources().getDisplayMetrics().density;
      if (a == MotionEvent.ACTION_DOWN) { dx = tx = x; dy = ty = y; tAt = SystemClock.uptimeMillis(); if (Store.p(Wall.this).getBoolean("deaf", false)) { Store.p(Wall.this).edit().remove("deaf").apply(); Widgets.glass(Wall.this); } if (web != null) web.run("window.__t&&__t('d'," + x / d + "," + y / d + ")"); if (film != null && film.web != null) film.web.run("window.__near&&__near()"); }
      // while the pages slide under the finger the home screen gets the whole phone: the film waits for a moment
      else if (a == MotionEvent.ACTION_MOVE) { if (!slides && film != null && Math.hypot(x - dx, y - dy) > 10 * d) { slides = true; film.hold(true); } if (slides) { Web.MAIN.removeCallbacks(rest); Web.MAIN.postDelayed(rest, 700); } }
      else if (a == MotionEvent.ACTION_UP || a == MotionEvent.ACTION_CANCEL) { boolean moved = Math.hypot(x - dx, y - dy) > 10 * d; if (moved && film != null) { slides = true; film.hold(true); } if (slides) { Web.MAIN.removeCallbacks(rest); Web.MAIN.postDelayed(rest, 420); } if (web != null) web.run("window.__t&&__t('" + (a == MotionEvent.ACTION_UP && !moved ? "u" : "c") + "'," + x / d + "," + y / d + ")"); }
    }
    @Override public Bundle onCommand(String action, int x, int y, int z, Bundle extras, boolean result) { if ("android.wallpaper.tap".equals(action) && web != null && web.w != null) { float d = getResources().getDisplayMetrics().density; web.run("window.__tap&&__tap(" + x / d + "," + y / d + ")"); } return super.onCommand(action, x, y, z, extras, result); }

    // ---- colours ----
    /** What lies around the widget: the calm colours of the sky and the ground now, without a picture. */
    private android.graphics.drawable.Drawable paper() {
      if (framed(Wall.this)) { java.io.File f = photo(Wall.this); if (f.exists()) try { Bitmap b = android.graphics.BitmapFactory.decodeFile(f.getPath()); if (b != null) { android.graphics.drawable.BitmapDrawable q = new android.graphics.drawable.BitmapDrawable(getResources(), b); q.setGravity(Gravity.FILL); return q; } } catch (Throwable e) { /* the plain colours then */ } int[] c = tones(); return new GradientDrawable(GradientDrawable.Orientation.TOP_BOTTOM, new int[] {dim(c[0], .82f), dim(c[1], .74f)}); }
      return new GradientDrawable(GradientDrawable.Orientation.TOP_BOTTOM, tones());
    }
    private int dim(int c, float f) { return Color.rgb((int) (Color.red(c) * f), (int) (Color.green(c) * f), (int) (Color.blue(c) * f)); }
    private int[] tones() { try { JSONArray a = new JSONArray(Store.get(Wall.this, "wallTones")); int[] c = new int[a.length()]; for (int i = 0; i < c.length; i++) { JSONArray q = a.getJSONArray(i); c[i] = Color.rgb(q.getInt(0), q.getInt(1), q.getInt(2)); } if (c.length > 1) return c; } catch (Exception e) { /* nothing painted yet */ } return new int[] {0xFF161D45, 0xFF2B3269, 0xFF223E30}; }
    /** Android tints its buttons and icon labels after the wallpaper. */
    public WallpaperColors onComputeColors() { try { Bitmap b = Bitmap.createBitmap(24, 48, Bitmap.Config.ARGB_8888); android.graphics.drawable.Drawable g = paper(); g.setBounds(0, 0, 24, 48); g.draw(new Canvas(b)); return WallpaperColors.fromBitmap(b); } catch (Throwable e) { return null; } }
    private void colours() { try { Engine.class.getMethod("notifyColorsChanged").invoke(this); } catch (Throwable e) { /* from Android 8.1 */ } if (film != null && root != null) root.setBackground(paper()); }
    private void plain(SurfaceHolder h) { try { Canvas c = h.lockCanvas(); android.graphics.drawable.Drawable g = paper(); g.setBounds(0, 0, W, H); g.draw(c); h.unlockCanvasAndPost(c); } catch (Throwable e) { /* nothing more to do */ } }

    /** The scene, played on a stage nobody sees, exactly as large as the widget. Every picture is taken off that stage and set into the widget. */
    final class Film implements ImageReader.OnImageAvailableListener {
      final int id, w, h; Eyes web; private final HandlerThread t = new HandlerThread("film", -4); private final Handler on; private final ImageReader r; private final VirtualDisplay d; private Presentation p; private Bitmap raw, pic; private Canvas g; private android.graphics.Path edge; private final android.graphics.Paint cut = new android.graphics.Paint(android.graphics.Paint.ANTI_ALIAS_FLAG), over = new android.graphics.Paint();
      private volatile boolean ready, hold, over_, asleep; private long last, count, since, took, slowest; private int gap = 30, calm; private final int least = "smooth".equals(Store.get(Wall.this, "wallPace")) ? 16 : 30;
      Film(int id, int w, int h) {
        this.id = id; this.w = w; this.h = h; t.start(); on = new Handler(t.getLooper()); r = ImageReader.newInstance(w, h, PixelFormat.RGBA_8888, 3); r.setOnImageAvailableListener(this, on);
        d = ((DisplayManager) getSystemService(DISPLAY_SERVICE)).createVirtualDisplay("Madison film", w, h, getResources().getDisplayMetrics().densityDpi, r.getSurface(), 0); p = stage(d); FrameLayout f = new FrameLayout(p.getContext()); p.setContentView(f); p.show();
        web = new Eyes(p.getContext(), w, h, true); web.w.setBackgroundColor(0xFF1B2350); f.addView(web.w, new FrameLayout.LayoutParams(w, h, Gravity.TOP | Gravity.LEFT)); web.w.loadUrl(Web.ROOT + "wall.html"); over.setXfermode(new android.graphics.PorterDuffXfermode(android.graphics.PorterDuff.Mode.SRC)); cut.setXfermode(new android.graphics.PorterDuffXfermode(android.graphics.PorterDuff.Mode.CLEAR));
        pic = Bitmap.createBitmap(w, h, Bitmap.Config.ARGB_8888); g = new Canvas(pic); float q = Widgets.round(Wall.this); edge = new android.graphics.Path(); edge.addRect(-2, -2, w + 2, h + 2, android.graphics.Path.Direction.CW); edge.addRoundRect(new android.graphics.RectF(0, 0, w, h), q, q, android.graphics.Path.Direction.CW); edge.setFillType(android.graphics.Path.FillType.EVEN_ODD);
        android.util.Log.i("Madison", "a film of " + w + " by " + h + " for widget " + id);
      }
      void tap(float x, float y) { float q = getResources().getDisplayMetrics().density; web.run("window.__tap&&__tap(" + x * w / q + "," + y * h / q + ")"); }
      void hold(boolean on_) { hold = on_; if (web != null) web.run("window.__rest&&__rest(" + on_ + ")"); }
      /** Behind the lock screen everything stands still, page and all. */
      void doze(boolean on_) { hold(on_ || slides); if (web == null || web.w == null) return; if (on_) web.w.onPause(); else { web.w.onResume(); web.w.resumeTimers(); web.run("window.__near&&__near()"); } }
      void wake() { asleep = false; hold = false; last = 0; since = 0; }
      /** Out of sight. The last picture is kept, so that the widget has one even after the phone was switched off. */
      void sleep() { asleep = true; if (web != null && web.w != null) web.w.onPause(); on.postDelayed(new Runnable() { public void run() { if (!ready || over_) return; try { Widgets.keep(Wall.this, pic); } catch (Throwable e) { Store.note(Wall.this, "keeping the picture", e); } } }, 250); }
      void end() { over_ = true; try { r.setOnImageAvailableListener(null, null); } catch (Exception e) { /* already closed */ } if (web != null) web.end(); web = null; try { p.dismiss(); } catch (Exception e) { /* already closed */ } d.release(); on.post(new Runnable() { public void run() { r.close(); t.quit(); } }); }
      @Override public void onImageAvailable(ImageReader r_) {
        Image i = null; try { i = r_.acquireLatestImage(); if (i == null || over_ || !ready || hold || asleep) return; long n = SystemClock.uptimeMillis(); if (n - last < gap * .72f) return; last = n; take(i); i.close(); i = null; long a = SystemClock.uptimeMillis(); if (!Widgets.film(Wall.this, id, pic)) { last = n + 3000; return; } pace(SystemClock.uptimeMillis() - n, SystemClock.uptimeMillis() - a); }
        catch (Throwable e) { Store.note(Wall.this, "a picture for the widget", e); last = SystemClock.uptimeMillis() + 2000; } finally { if (i != null) try { i.close(); } catch (Exception e) { /* already closed */ } }
      }
      private void take(Image i) {
        Image.Plane q = i.getPlanes()[0]; int wide = q.getRowStride() / 4; if (raw == null || raw.getWidth() != wide) raw = Bitmap.createBitmap(wide, h, Bitmap.Config.ARGB_8888); q.getBuffer().rewind(); raw.copyPixelsFromBuffer(q.getBuffer());
        g.drawBitmap(raw, 0, 0, over); g.drawPath(edge, cut);
      }
      /** How many pictures a second the phone hands over with ease. A phone that struggles gets fewer, one with time to spare gets more again. */
      private void pace(long all, long send) {
        count++; took += all; slowest = Math.max(slowest, all); long n = SystemClock.uptimeMillis(); if (since == 0) { since = n; count = took = slowest = 0; return; } if (n - since < 4000) return;
        float each = took / (float) Math.max(1, count); if (Store.p(Wall.this).getBoolean("test", false)) android.util.Log.i("Madison", String.format(java.util.Locale.US, "film: %.1f pictures a second, %.1f ms each, slowest %d, gap %d, shown after %d", count * 1000f / (n - since), each, slowest, gap, Beat.lag()));
        long lag = Beat.lag(); if (each > gap * .55f || lag > 280) { gap = Math.min(100, Math.round(gap * 1.3f)); calm = 0; } else if (each < gap * .3f && lag < 130 && gap > least && ++calm >= 2) { gap = Math.max(least, Math.round(gap / 1.25f)); calm = 0; } since = n; count = took = slowest = 0; final int fps = Math.round(1000f / gap); Web.MAIN.post(new Runnable() { public void run() { if (web != null) web.run("window.__film&&__film(" + fps + ")"); } });
      }
      void up() { on.postDelayed(new Runnable() { public void run() { ready = !over_; } }, 160); }
    }

    /** The page the simulation runs in. */
    final class Eyes extends Web {
      final int pw, ph; final boolean inside;
      Eyes(Context view, int w, int h, boolean film) { super(Wall.this, view); pw = w; ph = h; inside = film; }
      @Override void lost() { MAIN.post(new Runnable() { public void run() { if (web == Eyes.this || film != null && film.web == Eyes.this) build(); } }); }
      @JavascriptInterface public String wall() { try { float d = getResources().getDisplayMetrics().density; int wd = Math.round(pw / d), hd = Math.round(ph / d); float[] f = Widgets.fit(wd, inside ? hd : Math.max(172, wd), false); return new JSONObject().put("frame", inside).put("left", f[4]).put("clear", inside ? f[10] : f[10] + 60).put("round", 0).put("saver", saving(c)).put("pace", Store.get(c, "wallPace")).toString(); } catch (Exception e) { return "{}"; } }
      @JavascriptInterface public void slow(boolean on) {}
      @JavascriptInterface public void up() { android.util.Log.i("Madison", "the live scene runs"); MAIN.post(new Runnable() { public void run() { if (film != null && film.web == Eyes.this) film.up(); } }); }
      @JavascriptInterface public void look(final String ink, final String tones, final String temps) { MAIN.post(new Runnable() { public void run() {
        String t = ink + tones + temps; if (t.equals(Store.get(c, "wallLook"))) return; Store.p(c).edit().putString("wallLook", t).putString("wallTones", tones).putString("wallInk", ink).putString("wallTemps", temps).apply(); colours(); if (!isPreview() && live(c)) Widgets.glass(c);
      } }); }
      /** The live page has fresh weather and prayer times: nobody else has to ask for them. */
      @JavascriptInterface public void changed(String k) { if ("soon".equals(k)) { MAIN.post(new Runnable() { public void run() { Widgets.minute(c); } }); return; } if (!"live".equals(k)) return; Widgets.lastFresh = System.currentTimeMillis(); MAIN.post(new Runnable() { public void run() { Pray.plan(c); Widgets.overlays(c); DayWidget.all(c); } }); }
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
