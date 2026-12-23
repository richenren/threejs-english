package com.example.kids;
import com.example.kids.desktop.DesktopDataDir;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
@SpringBootApplication public class Application {
  public static void main(String[] args) {
    SpringApplication app = new SpringApplication(Application.class);
    app.addInitializers(ctx -> DesktopDataDir.apply(ctx.getEnvironment()));
    app.run(args);
  }
}