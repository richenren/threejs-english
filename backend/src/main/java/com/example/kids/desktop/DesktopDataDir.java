package com.example.kids.desktop;

import java.awt.GraphicsEnvironment;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.HashMap;
import java.util.Map;
import java.util.Optional;
import java.util.Properties;
import javax.swing.JFileChooser;
import org.springframework.core.env.ConfigurableEnvironment;
import org.springframework.core.env.MapPropertySource;

/**
 * Decides where the H2 database file lives before the context is refreshed.
 * Registered from Application.main via SpringApplication.addInitializers.
 *
 * Priority: explicit DB_URL (env/system property) > kids.data-dir / KIDS_DATA_DIR
 * > path saved in ~/kids-english/app.properties > first-run folder picker
 * (default ~/kids-english). The chooser's choice is persisted so later runs
 * stay silent; transient overrides (system property / env) are not saved.
 */
public final class DesktopDataDir {

  private static final String CONFIG_DIR = "kids-english";
  private static final String CONFIG_FILE = "app.properties";
  private static final String CONFIG_KEY = "dataDir";

  private DesktopDataDir() {}

  public static void apply(ConfigurableEnvironment environment) {
    if (System.getProperty("DB_URL") != null || System.getenv("DB_URL") != null) {
      return; // Explicit database configuration always wins.
    }
    Path configDir = Path.of(System.getProperty("user.home")).resolve(CONFIG_DIR);
    Path configFile = configDir.resolve(CONFIG_FILE);

    // Only desktop (packaged exe) runs relocate the database; plain dev/test
    // runs keep the ./data/kids default from application.yml.
    Optional<Path> explicit = explicitDataDir();
    boolean desktopMode = Boolean.parseBoolean(System.getProperty("kids.desktop.enabled", ""))
        || Boolean.parseBoolean(System.getenv("KIDS_DESKTOP_ENABLED"))
        || explicit.isPresent()
        || Files.isRegularFile(configFile);
    if (!desktopMode) return;

    Path dataDir = explicit
        .or(() -> readSaved(configFile))
        .orElseGet(() -> chooseInteractively(configDir));
    try {
      Files.createDirectories(dataDir);
    } catch (IOException e) {
      System.err.println("[kids] Cannot create data dir " + dataDir + " : " + e.getMessage());
    }
    if (explicit.isEmpty()) {
      saveQuietly(configFile, dataDir);
    }

    String h2Path = dataDir.toAbsolutePath().toString().replace('\\', '/');
    Map<String, Object> props = new HashMap<>();
    props.put("DB_URL", "jdbc:h2:file:" + h2Path + "/kids;MODE=MySQL;DATABASE_TO_LOWER=TRUE");
    environment.getPropertySources().addFirst(new MapPropertySource("kidsDataDir", props));
    System.out.println("[kids] Data directory: " + dataDir.toAbsolutePath());
  }

  private static Optional<Path> explicitDataDir() {
    String v = System.getProperty("kids.data-dir");
    if (v == null || v.isBlank()) v = System.getenv("KIDS_DATA_DIR");
    return (v == null || v.isBlank()) ? Optional.empty() : Optional.of(Path.of(v.trim()));
  }

  private static Optional<Path> readSaved(Path configFile) {
    if (!Files.isRegularFile(configFile)) return Optional.empty();
    Properties props = new Properties();
    try (InputStream in = Files.newInputStream(configFile)) {
      props.load(in);
    } catch (IOException e) {
      return Optional.empty();
    }
    String v = props.getProperty(CONFIG_KEY);
    return (v == null || v.isBlank()) ? Optional.empty() : Optional.of(Path.of(v.trim()));
  }

  private static Path chooseInteractively(Path configDir) {
    Path fallback = configDir;
    if (GraphicsEnvironment.isHeadless()) return fallback;
    try {
      JFileChooser chooser = new JFileChooser();
      chooser.setDialogTitle("首次运行：请选择学习数据保存位置");
      chooser.setFileSelectionMode(JFileChooser.DIRECTORIES_ONLY);
      chooser.setApproveButtonText("保存到这里");
      chooser.setSelectedFile(fallback.toFile());
      if (chooser.showOpenDialog(null) == JFileChooser.APPROVE_OPTION) {
        return chooser.getSelectedFile().toPath();
      }
    } catch (Throwable ignored) {
      // Fall through to the default directory.
    }
    return fallback;
  }

  private static void saveQuietly(Path configFile, Path dataDir) {
    try {
      Files.createDirectories(configFile.getParent());
      Properties props = new Properties();
      if (Files.isRegularFile(configFile)) {
        try (InputStream in = Files.newInputStream(configFile)) {
          props.load(in);
        }
      }
      props.setProperty(CONFIG_KEY, dataDir.toAbsolutePath().toString());
      try (OutputStream out = Files.newOutputStream(configFile)) {
        props.store(out, "kids-english desktop settings");
      }
    } catch (IOException e) {
      System.err.println("[kids] Cannot save config " + configFile + " : " + e.getMessage());
    }
  }
}
