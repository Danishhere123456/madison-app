package com.danish.madison;

import android.content.ContentProvider;
import android.content.ContentValues;
import android.content.Context;
import android.database.Cursor;
import android.net.Uri;
import android.os.ParcelFileDescriptor;
import android.os.SystemClock;
import android.widget.RemoteViews;
import java.io.File;
import java.io.FileOutputStream;

/** Tells how promptly the home screen shows the pictures of the film. Now and then one of them brings a single clear point with it, which the home screen fetches from here at the moment it sets the
 *  picture; the time in between is how far it lags behind. */
public class Beat extends ContentProvider {
  private static final Uri NONE = Uri.parse("android.resource://com.danish.madison/" + R.drawable.dot); private static int n; private static long sent, heard; private static boolean out; private static volatile long lag = -1;
  /** How long the last one took, or -1 if nothing has come back yet. */
  static long lag() { return lag; }
  static void with(RemoteViews v) {
    long t = SystemClock.uptimeMillis(); n++;
    if (out && (heard >= sent || t - sent > 3000)) { v.setImageViewUri(R.id.beat, NONE); out = false; } else if (!out && t - sent > 2500) { sent = t; out = true; v.setImageViewUri(R.id.beat, Uri.parse("content://com.danish.madison.beat/" + n)); }
  }
  @Override public boolean onCreate() { return true; }
  @Override public String getType(Uri u) { return "image/png"; }
  @Override public ParcelFileDescriptor openFile(Uri u, String mode) throws java.io.FileNotFoundException {
    long t = SystemClock.uptimeMillis(); if (t - sent < 20000) { lag = t - sent; heard = t; }
    try { File f = new File(getContext().getCacheDir(), "dot.png"); if (!f.exists() || f.length() == 0) { File q = new File(getContext().getCacheDir(), "dot" + t); FileOutputStream o = new FileOutputStream(q); android.graphics.Bitmap.createBitmap(1, 1, android.graphics.Bitmap.Config.ARGB_8888).compress(android.graphics.Bitmap.CompressFormat.PNG, 100, o); o.close(); q.renameTo(f); } return ParcelFileDescriptor.open(f, ParcelFileDescriptor.MODE_READ_ONLY); } catch (Exception e) { throw new java.io.FileNotFoundException(); }
  }
  @Override public Cursor query(Uri u, String[] p, String s, String[] a, String o) { return null; }
  @Override public Uri insert(Uri u, ContentValues v) { return null; }
  @Override public int delete(Uri u, String s, String[] a) { return 0; }
  @Override public int update(Uri u, ContentValues v, String s, String[] a) { return 0; }
}
