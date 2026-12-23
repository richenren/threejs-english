package com.example.kids.desktop;

import java.awt.Desktop;
import java.awt.GraphicsEnvironment;
import java.net.URI;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.context.event.ApplicationReadyEvent;
import org.springframework.context.ApplicationListener;
import org.springframework.stereotype.Component;

/** Opens the kid page in the default browser once the packaged app is ready. */
@Component
public class DesktopBrowserOpener implements ApplicationListener<ApplicationReadyEvent> {

  private static final Logger log = LoggerFactory.getLogger(DesktopBrowserOpener.class);

  private final boolean autoOpen;
  private final int port;

  public DesktopBrowserOpener(
      @Value("${kids.desktop.auto-open-browser:true}") boolean autoOpen,
      @Value("${server.port:18182}") int port) {
    this.autoOpen = autoOpen;
    this.port = port;
  }

  @Override
  public void onApplicationEvent(ApplicationReadyEvent event) {
    String url = "http://localhost:" + port + "/";
    if (!autoOpen || GraphicsEnvironment.isHeadless() || !Desktop.isDesktopSupported()) {
      log.info("kids-english ready at {}", url);
      return;
    }
    try {
      Desktop.getDesktop().browse(URI.create(url));
      log.info("Opened browser at {}", url);
    } catch (Exception e) {
      log.warn("Cannot open browser automatically; please visit {} manually", url, e);
    }
  }
}
