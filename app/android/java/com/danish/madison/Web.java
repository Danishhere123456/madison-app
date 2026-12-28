package com.danish.madison;

import android.content.Context;
import android.os.Handler;
import android.os.Looper;
import android.util.Base64;
import android.webkit.JavascriptInterface;
import android.webkit.RenderProcessGoneDetail;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import java.io.InputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.util.Arrays;
import java.util.HashMap;
import java.util.HashSet;
import java.util.Map;
import java.util.Set;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

/** The page the picture is drawn in. Its files come out of the app itself, and it can only reach the weather, sky and prayer services. */
class Web {
  static final String AT = "appassets.androidplatform.net", ROOT = "https://" + AT + "/www/";
  static final Set<String> MAY = new HashSet<String>(Arrays.asList("api.open-meteo.com", "api.weather.gov", "api.aladhan.com", "www.nohrsc.noaa.gov", "aa.usno.navy.mil"));
  static final ExecutorService NET = Executors.newFixedThreadPool(6);
  static final Handler MAIN = new Handler(Looper.getMainLooper());
  final Context c; WebView w; boolean gone;

  Web(Context c, Context view) {
    this.c = c.getApplicationContext(); w = new WebView(view);
    WebSettings s = w.getSettings(); s.setJavaScriptEnabled(true); s.setAllowFileAccess(false); s.setAllowContentAccess(false); s.setCacheMode(WebSettings.LOAD_NO_CACHE); s.setTextZoom(100); s.setMediaPlaybackRequiresUserGesture(false); s.setSupportZoom(false);
    w.setVerticalScrollBarEnabled(false); w.setHorizontalScrollBarEnabled(false); w.setOverScrollMode(WebView.OVER_SCROLL_NEVER); w.addJavascriptInterface(this, "Native");
    w.setWebViewClient(new WebViewClient() {
      @Override public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) { return file(r.getUrl()); }
      @Override public boolean shouldOverrideUrlLoading(WebView v, String u) { return !u.startsWith(ROOT); }
      // Android may take the page's memory back at any time; begin again rather than fall over.
      public boolean onRenderProcessGone(WebView v, RenderProcessGoneDetail d) { gone = true; lost(); return true; }
    });
  }
  void lost() {}
  void run(final String js) { MAIN.post(new Runnable() { public void run() { if (w != null && !gone) try { w.evaluateJavascript(js, null); } catch (Exception e) { Store.note(c, "page", e); } } }); }
  void end() { try { if (w != null) { w.removeJavascriptInterface("Native"); w.destroy(); } } catch (Exception e) { /* already gone */ } w = null; }

  private WebResourceResponse file(android.net.Uri u) {
    Map<String, String> h = new HashMap<String, String>(); h.put("Cache-Control", "no-store");
    try {
      if (AT.equals(u.getHost()) && u.getPath() != null && u.getPath().startsWith("/www/") && !u.getPath().contains("..")) {
        String p = u.getPath().substring(1), e = p.substring(p.lastIndexOf('.') + 1);
        String t = e.equals("html") ? "text/html" : e.equals("js") ? "text/javascript" : e.equals("css") ? "text/css" : e.equals("webp") ? "image/webp" : e.equals("woff2") ? "font/woff2" : "application/octet-stream";
        return new WebResourceResponse(t, t.startsWith("text") ? "utf-8" : null, 200, "OK", h, c.getAssets().open(p));
      }
    } catch (Exception e) { /* not one of ours */ }
    return new WebResourceResponse("text/plain", "utf-8", 404, "Not found", h, new ByteArrayInputStream(new byte[0]));
  }

  // ---- what the page may ask for ----
  @JavascriptInterface public String zone() { return java.util.TimeZone.getDefault().getID(); }
  @JavascriptInterface public String get(String k) { return Store.get(c, k); }
  @JavascriptInterface public void set(String k, String v) { Store.set(c, k, v); }
  @JavascriptInterface public void fetch(final String id, final String url) {
    NET.execute(new Runnable() { public void run() {
      int code = 0; String body = ""; HttpURLConnection h = null;
      try {
        URL u = new URL(url); if (!"https".equals(u.getProtocol()) || !MAY.contains(u.getHost())) throw new SecurityException(u.getHost());
        h = (HttpURLConnection) u.openConnection(); h.setConnectTimeout(9000); h.setReadTimeout(13000); h.setUseCaches(false); h.setRequestProperty("User-Agent", "MadisonView/1.0 (personal Android widget)"); h.setRequestProperty("Accept", "application/json, text/html, */*");
        code = h.getResponseCode(); InputStream in = code < 400 ? h.getInputStream() : h.getErrorStream(); ByteArrayOutputStream o = new ByteArrayOutputStream();
        if (in != null) { byte[] b = new byte[16384]; int n; while ((n = in.read(b)) > 0 && o.size() < 4000000) o.write(b, 0, n); in.close(); }
        body = Base64.encodeToString(o.toByteArray(), Base64.NO_WRAP);
      } catch (Exception e) { code = 0; } finally { if (h != null) h.disconnect(); }
      run_("window.__net&&__net('" + id.replaceAll("[^a-z0-9]", "") + "'," + code + ",'" + body + "')");
    } });
  }
  void run_(String js) { run(js); }
}
