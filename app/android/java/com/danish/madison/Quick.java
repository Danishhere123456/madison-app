package com.danish.madison;

/** The box that comes up over the home screen to add tasks by typing or speaking. */
public class Quick extends Page {
  @Override String where() { return "mic".equals(getIntent().getAction()) ? "#quick-mic" : "#quick"; }
}
