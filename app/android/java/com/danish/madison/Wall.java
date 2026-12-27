package com.danish.madison;

import android.animation.ValueAnimator;
import android.app.Presentation;
import android.app.WallpaperInfo;
import android.app.WallpaperManager;
import android.app.WallpaperColors;
import android.content.Context;
import android.content.Intent;
import android.graphics.Bitmap;
import android.graphics.Canvas;
import android.graphics.Color;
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
import android.view.View;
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
  private static final List<En> ALL = new ArrayList<En>(); private static long asked = -1; private static boolean was;
  /** Is it the wallpaper of this phone right now? */
  static boolean live(Context c) {
    long n = SystemClock.elapsedRealtime(); if (asked >= 0 && n - asked < 1500) return was; asked = n;
    try { WallpaperInfo i = WallpaperManager.getInstance(c).getWallpaperInfo(); was = i != null && c.getPackageName().equals(i.getPackageName()); } catch (Exception e) { was = false; } return was;
  }
  static void forget() { asked = -1; }
  /** Only inside the widget, not on the whole screen. */
  static boolean framed(Context c) { return "frame".equals(Store.get(c, "wallMode")) && !Store.p(c).getBoolean("wallStill", false); }
  static void tell(String js) { for (En e : ALL) if (e.web != null) e.web.run(js); }
  static boolean seen() { for (En e : ALL) if (e.seen && !e.isPreview()) return true; return false; }
  static void again() { for (En e : new ArrayList<En>(ALL)) e.build(); }
  /** Which home screen page is in front, counted from 0. */
  static float page() { for (En e : ALL) if (!e.isPreview()) return e.page(); return 0; }

  @Override public Engine onCreateEngine() { return new En(); }

  final class En extends Engine {
    VirtualDisplay display; Presentation win; FrameLayout root; Eyes web; int W, H; float off, step, own; boolean seen, moves, pano = true; Rect frame; float at; private long sent; private float dx, dy; private int still; private boolean moved, dragging; private float from; private ValueAnimator glide;

    @Override public void onCreate(SurfaceHolder h) { super.onCreate(h); setTouchEventsEnabled(true); setOffsetNotificationsEnabled(true); ALL.add(this); }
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
      ALL.remove(this); shut(); super.onDestroy(); if (display != null) { display.release(); display = null; }
      if (!isPreview()) Web.MAIN.postDelayed(new Runnable() { public void run() { forget(); if (!live(App.me)) Widgets.paint(App.me, false, null); } }, 700);
    }
    private void open() {
      win = new Presentation(Wall.this, display.getDisplay(), R.style.Wall); android.view.Window q = win.getWindow(); q.addFlags(WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE | WindowManager.LayoutParams.FLAG_NOT_TOUCHABLE | WindowManager.LayoutParams.FLAG_HARDWARE_ACCELERATED | WindowManager.LayoutParams.FLAG_LAYOUT_NO_LIMITS | WindowManager.LayoutParams.FLAG_LAYOUT_IN_SCREEN);
      root = new FrameLayout(win.getContext()); win.setContentView(root); win.show(); build();
    }
    private void shut() { if (glide != null) glide.cancel(); if (web != null) { root.removeAllViews(); web.end(); web = null; } if (win != null) try { win.dismiss(); } catch (Exception e) { /* already closed */ } win = null; }
    /** Lay the picture out: two screens wide, or as wide as the widget's frame. */
    void build() {
      if (win == null) return; Context c = Wall.this; if (web != null) { root.removeAllViews(); web.end(); web = null; }
      frame = null; pano = true; int w = W < H ? W * 2 : (int) (W * 1.6f), h = H, y = 0; JSONObject o = Store.obj(c, "wallFrame");
      if (framed(c) && !isPreview()) { if (o.has("w")) { frame = new Rect(o.optInt("x"), o.optInt("y"), o.optInt("x") + o.optInt("w"), o.optInt("y") + o.optInt("h")); at = (float) o.optDouble("page", 0); pano = o.optBoolean("two"); w = frame.width() + (pano ? W : 0); h = frame.height(); y = frame.top; } else { root.setBackground(paper()); tell2(); return; } }
      root.setBackground(paper()); web = new Eyes(win.getContext()); web.w.setBackgroundColor(frame != null ? Color.TRANSPARENT : 0xFF1B2350); FrameLayout.LayoutParams p = new FrameLayout.LayoutParams(w, h, Gravity.TOP | Gravity.LEFT); p.topMargin = y; p.rightMargin = -w; root.addView(web.w, p); place(); if (seen || isPreview()) wake(); web.w.loadUrl(Web.ROOT + "wall.html"); tell2();
    }
    private void tell2() { if (!isPreview()) Web.MAIN.postDelayed(new Runnable() { public void run() { forget(); if (live(App.me)) Widgets.glass(App.me); } }, 600); }
    float page() { return step > 0.001f ? off / step : 0; }
    /** Follow the pages. The whole picture is already painted, so sliding it costs almost nothing. */
    void place() {
      if (web == null || web.w == null) return; float x;
      if (frame != null) x = frame.left + (at - page()) * W; else { float f = moves || off > 0 && off != .5f ? off : own; x = -f * (web.w.getLayoutParams().width - W); }
      web.w.setTranslationX(x);
    }
    @Override public void onOffsetsChanged(float x, float y, float xs, float ys, int px, int py) { if (Math.abs(x - off) > .002f) { moves = true; moved = true; still = 0; if (Store.p(Wall.this).getBoolean("wallStill", false)) Store.p(Wall.this).edit().putBoolean("wallStill", false).apply(); } off = x; step = xs; place(); if (web != null && SystemClock.uptimeMillis() - sent > 120) web.run("window.__off&&__off(" + x + ")"); }
    @Override public void onVisibilityChanged(boolean v) { seen = v; if (web == null || web.w == null) return; if (v) wake(); else web.w.onPause(); }
    private void wake() { if (web == null || web.w == null) return; web.w.onResume(); web.w.resumeTimers(); web.run("window.__wake&&__wake()"); }

    // ---- touch: the home screen keeps every gesture, the picture feels it too ----
    @Override public void onTouchEvent(MotionEvent e) {
      super.onTouchEvent(e); if (web == null || web.w == null) return; int a = e.getActionMasked(); float x = e.getX(), y = e.getY(); long n = SystemClock.uptimeMillis();
      if (a == MotionEvent.ACTION_DOWN) { dx = x; dy = y; moved = false; dragging = false; from = own; send("d", x, y); sent = n; }
      else if (a == MotionEvent.ACTION_MOVE) { if (n - sent >= 24) { sent = n; send("m", x, y); } if (!dragging && Math.abs(x - dx) > W * .06f && Math.abs(x - dx) > 1.5f * Math.abs(y - dy)) dragging = true; if (dragging && !moves && still >= 2 && frame == null) { if (glide != null) glide.cancel(); own = Math.max(0, Math.min(1, from - (x - dx) / W)); place(); } }
      else if (a == MotionEvent.ACTION_UP || a == MotionEvent.ACTION_CANCEL) {
        send(a == MotionEvent.ACTION_UP ? "u" : "c", x, y);
        // some home screens never say which page is in front: then the picture follows the finger by itself
        if (dragging && !moves && !moved && Math.abs(x - dx) > W * .2f) { still++; if (still == 3) { Store.p(Wall.this).edit().putBoolean("wallStill", true).apply(); if (frame != null) build(); } if (still > 2) { final float to = Math.abs(x - dx) > W * .2f ? x < dx ? 1 : 0 : from; glide = ValueAnimator.ofFloat(own, to); glide.setDuration(320); glide.setInterpolator(new DecelerateInterpolator(1.6f)); glide.addUpdateListener(new ValueAnimator.AnimatorUpdateListener() { public void onAnimationUpdate(ValueAnimator v) { own = (Float) v.getAnimatedValue(); place(); } }); glide.start(); } }
        dragging = false;
      }
    }
    private void send(String k, float x, float y) { float d = getResources().getDisplayMetrics().density; web.run("window.__t&&__t('" + k + "'," + (x - web.w.getTranslationX()) / d + "," + (y - (frame != null ? frame.top : 0)) / d + ")"); }
    @Override public Bundle onCommand(String action, int x, int y, int z, Bundle extras, boolean result) { if ("android.wallpaper.tap".equals(action) && web != null && web.w != null) { float d = getResources().getDisplayMetrics().density, v = y - (frame != null ? frame.top : 0); if (frame == null || v >= 0 && v < frame.height()) web.run("window.__tap&&__tap(" + (x - web.w.getTranslationX()) / d + "," + v / d + ")"); } return super.onCommand(action, x, y, z, extras, result); }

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
      @JavascriptInterface public String wall() { try { float d = getResources().getDisplayMetrics().density; int wd = Math.round((frame != null ? frame.width() : W) / d), hd = Math.round((frame != null ? frame.height() : H) / d); float[] f = Widgets.fit(wd, frame != null ? hd : 172, pano); return new JSONObject().put("pano", pano).put("band", frame != null).put("screen", W / d).put("wide", frame != null ? frame.width() / d : W / d).put("left", f[4]).put("clear", f[5]).put("round", frame != null ? Widgets.round(c) / d : 0).put("clearBg", frame != null).toString(); } catch (Exception e) { return "{\"pano\":true}"; } }
      /** A phone that cannot keep up: leave the finger to the home screen alone, so that nothing ever has to wait for the picture. A tap still counts. */
      @JavascriptInterface public void slow(final boolean on) { MAIN.post(new Runnable() { public void run() { setTouchEventsEnabled(!on); } }); }
      @JavascriptInterface public void up() { android.util.Log.i("Madison", "the live wallpaper runs"); }
      @JavascriptInterface public void look(final String ink, final String tones, final int temp) { MAIN.post(new Runnable() { public void run() {
        String t = ink + tones + temp; if (t.equals(Store.get(c, "wallLook"))) return; Store.p(c).edit().putString("wallLook", t).putString("wallTones", tones).putString("wallInk", ink).putInt("wallTemp", temp).apply(); colours(); if (!isPreview() && live(c)) Widgets.glass(c);
      } }); }
      @JavascriptInterface public void changed(String k) {}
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
