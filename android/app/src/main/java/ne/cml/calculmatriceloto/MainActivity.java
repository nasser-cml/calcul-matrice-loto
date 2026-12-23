package ne.cml.calculmatriceloto;

import android.annotation.SuppressLint;
import android.app.Activity;
import android.app.DownloadManager;
import android.content.ActivityNotFoundException;
import android.content.ContentValues;
import android.content.Context;
import android.content.Intent;
import android.graphics.Bitmap;
import android.graphics.Color;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.Environment;
import android.provider.MediaStore;
import android.util.Base64;
import android.view.View;
import android.view.ViewGroup;
import android.webkit.CookieManager;
import android.webkit.JavascriptInterface;
import android.webkit.URLUtil;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceError;
import android.webkit.WebResourceRequest;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.FrameLayout;
import android.widget.ProgressBar;
import android.widget.Toast;

import androidx.core.content.FileProvider;

import java.io.File;
import java.io.FileOutputStream;
import java.io.OutputStream;
import java.text.SimpleDateFormat;
import java.util.ArrayList;
import java.util.Date;
import java.util.List;
import java.util.Locale;

/**
 * Application Android « Calcul Matrice Loto et PMU » :
 * ouvre l'application web CML en plein écran (https://calcul-matrice-loto.pages.dev).
 * Toutes les mises à jour du site arrivent donc automatiquement dans l'application.
 */
public class MainActivity extends Activity {

    static final String SITE = "https://calcul-matrice-loto.pages.dev/";
    static final String HOTE = "calcul-matrice-loto.pages.dev";
    static final int CHOIX_FICHIER = 41;

    WebView web;
    ProgressBar barre;
    ValueCallback<Uri[]> rappelFichier;
    Uri photoUri;
    boolean horsLigne = false;

    @SuppressLint({"SetJavaScriptEnabled", "AddJavascriptInterface"})
    @Override
    protected void onCreate(Bundle etat) {
        super.onCreate(etat);

        FrameLayout racine = new FrameLayout(this);
        racine.setBackgroundColor(Color.parseColor("#0d3b66"));
        racine.setFitsSystemWindows(true); // Android 15 : ne pas passer sous la barre d'état ni sous la barre de navigation
        web = new WebView(this);
        racine.addView(web, new FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));
        barre = new ProgressBar(this, null, android.R.attr.progressBarStyleHorizontal);
        barre.setMax(100);
        FrameLayout.LayoutParams lp = new FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 8);
        racine.addView(barre, lp);
        setContentView(racine);

        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setDatabaseEnabled(true);
        s.setLoadWithOverviewMode(true);
        s.setUseWideViewPort(true);
        s.setSupportZoom(false);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setSupportMultipleWindows(false);
        s.setJavaScriptCanOpenWindowsAutomatically(true);
        s.setAllowFileAccess(false);
        s.setUserAgentString(s.getUserAgentString() + " CMLAndroid/1.0");

        CookieManager cm = CookieManager.getInstance();
        cm.setAcceptCookie(true);
        cm.setAcceptThirdPartyCookies(web, true);

        web.addJavascriptInterface(new Pont(), "CMLAndroid");
        web.setWebViewClient(new Client());
        web.setWebChromeClient(new Chrome());
        web.setDownloadListener((url, ua, cd, mime, taille) -> telecharger(url, cd, mime));

        if (etat != null) {
            web.restoreState(etat);
        } else {
            web.loadUrl(adresseDepart(getIntent()));
        }
    }

    String adresseDepart(Intent i) {
        Uri u = i != null ? i.getData() : null;
        if (u != null && HOTE.equals(u.getHost())) return u.toString();
        return SITE;
    }

    @Override
    protected void onNewIntent(Intent i) {
        super.onNewIntent(i);
        Uri u = i.getData();
        if (u != null && HOTE.equals(u.getHost())) web.loadUrl(u.toString());
    }

    @Override
    protected void onSaveInstanceState(Bundle etat) {
        super.onSaveInstanceState(etat);
        web.saveState(etat);
    }

    @Override
    protected void onResume() {
        super.onResume();
        web.onResume();
        CookieManager.getInstance().flush();
    }

    @Override
    protected void onPause() {
        web.onPause();
        CookieManager.getInstance().flush();
        super.onPause();
    }

    @SuppressWarnings("deprecation")
    @Override
    public void onBackPressed() {
        if (web.canGoBack()) web.goBack();
        else moveTaskToBack(true);
    }

    // ---------- Navigation : le site CML reste dans l'application, le reste s'ouvre à l'extérieur ----------
    class Client extends WebViewClient {
        @Override
        public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) {
            return ouvrir(r.getUrl());
        }

        @Override
        public void onPageStarted(WebView v, String url, Bitmap ic) {
            barre.setVisibility(View.VISIBLE);
        }

        @Override
        public void onPageFinished(WebView v, String url) {
            barre.setVisibility(View.GONE);
            CookieManager.getInstance().flush();
        }

        @Override
        public void onReceivedError(WebView v, WebResourceRequest r, WebResourceError e) {
            if (r.isForMainFrame() && !horsLigne) {
                horsLigne = true;
                v.loadUrl("file:///android_asset/hors_ligne.html");
            }
        }
    }

    boolean ouvrir(Uri u) {
        String sch = u.getScheme() == null ? "" : u.getScheme();
        if (("https".equals(sch) || "http".equals(sch)) && HOTE.equals(u.getHost())) return false;
        try {
            Intent i;
            if ("intent".equals(sch)) {
                i = Intent.parseUri(u.toString(), Intent.URI_INTENT_SCHEME);
            } else {
                i = new Intent(Intent.ACTION_VIEW, u);
            }
            i.addCategory(Intent.CATEGORY_BROWSABLE);
            startActivity(i);
        } catch (ActivityNotFoundException | java.net.URISyntaxException ex) {
            Toast.makeText(this, "Aucune application pour ouvrir ce lien", Toast.LENGTH_SHORT).show();
        }
        return true;
    }

    // ---------- Photo du ticket et choix de fichier ----------
    class Chrome extends WebChromeClient {
        @Override
        public void onProgressChanged(WebView v, int p) {
            barre.setProgress(p);
        }

        @Override
        public boolean onShowFileChooser(WebView v, ValueCallback<Uri[]> rappel, FileChooserParams params) {
            if (rappelFichier != null) rappelFichier.onReceiveValue(null);
            rappelFichier = rappel;

            List<Intent> extras = new ArrayList<>();
            boolean image = false;
            for (String t : params.getAcceptTypes()) if (t != null && t.startsWith("image")) image = true;
            if (image || params.isCaptureEnabled()) {
                try {
                    File dossier = new File(getCacheDir(), "photos");
                    dossier.mkdirs();
                    File f = new File(dossier, "ticket_" + System.currentTimeMillis() + ".jpg");
                    photoUri = FileProvider.getUriForFile(MainActivity.this, getPackageName() + ".fichiers", f);
                    Intent cam = new Intent(MediaStore.ACTION_IMAGE_CAPTURE);
                    cam.putExtra(MediaStore.EXTRA_OUTPUT, photoUri);
                    cam.addFlags(Intent.FLAG_GRANT_WRITE_URI_PERMISSION | Intent.FLAG_GRANT_READ_URI_PERMISSION);
                    extras.add(cam);
                } catch (Exception e) {
                    photoUri = null;
                }
            }
            Intent galerie = params.createIntent();
            galerie.putExtra(Intent.EXTRA_ALLOW_MULTIPLE, params.getMode() == FileChooserParams.MODE_OPEN_MULTIPLE);
            Intent choix = Intent.createChooser(galerie, "Choisir une photo");
            choix.putExtra(Intent.EXTRA_INITIAL_INTENTS, extras.toArray(new Intent[0]));
            try {
                startActivityForResult(choix, CHOIX_FICHIER);
            } catch (ActivityNotFoundException e) {
                rappelFichier = null;
                return false;
            }
            return true;
        }
    }

    @Override
    protected void onActivityResult(int req, int res, Intent data) {
        super.onActivityResult(req, res, data);
        if (req != CHOIX_FICHIER || rappelFichier == null) return;
        Uri[] r = null;
        if (res == RESULT_OK) {
            if (data != null && (data.getData() != null || data.getClipData() != null)) {
                if (data.getClipData() != null) {
                    int n = data.getClipData().getItemCount();
                    r = new Uri[n];
                    for (int k = 0; k < n; k++) r[k] = data.getClipData().getItemAt(k).getUri();
                } else {
                    r = new Uri[]{data.getData()};
                }
            } else if (photoUri != null) {
                r = new Uri[]{photoUri};
            }
        }
        rappelFichier.onReceiveValue(r);
        rappelFichier = null;
    }

    // ---------- Téléchargements (programme PDF, images) ----------
    void telecharger(String url, String cd, String mime) {
        if (url.startsWith("blob:")) {
            web.evaluateJavascript("(function(){var x=new XMLHttpRequest();x.open('GET','" + url + "');x.responseType='blob';" +
                    "x.onload=function(){var f=new FileReader();f.onloadend=function(){CMLAndroid.enregistrer(f.result,'')};f.readAsDataURL(x.response)};x.send()})()", null);
            return;
        }
        if (url.startsWith("data:")) {
            new Pont().enregistrer(url, "");
            return;
        }
        try {
            String nom = URLUtil.guessFileName(url, cd, mime);
            DownloadManager.Request r = new DownloadManager.Request(Uri.parse(url));
            r.setMimeType(mime);
            r.addRequestHeader("User-Agent", web.getSettings().getUserAgentString());
            r.setNotificationVisibility(DownloadManager.Request.VISIBILITY_VISIBLE_NOTIFY_COMPLETED);
            r.setDestinationInExternalPublicDir(Environment.DIRECTORY_DOWNLOADS, nom);
            ((DownloadManager) getSystemService(Context.DOWNLOAD_SERVICE)).enqueue(r);
            Toast.makeText(this, "Téléchargement : " + nom, Toast.LENGTH_SHORT).show();
        } catch (Exception e) {
            ouvrir(Uri.parse(url));
        }
    }

    class Pont {
        @JavascriptInterface
        public void enregistrer(String dataUrl, String nomPropose) {
            try {
                int v = dataUrl.indexOf(',');
                String entete = dataUrl.substring(5, v);
                String mime = entete.split(";")[0];
                byte[] octets = Base64.decode(dataUrl.substring(v + 1), Base64.DEFAULT);
                String ext = mime.contains("png") ? ".png" : mime.contains("jpeg") ? ".jpg" : mime.contains("pdf") ? ".pdf" : "";
                String nom = (nomPropose == null || nomPropose.isEmpty())
                        ? "CML_" + new SimpleDateFormat("yyyyMMdd_HHmmss", Locale.FRANCE).format(new Date()) + ext : nomPropose;
                OutputStream o;
                if (Build.VERSION.SDK_INT >= 29) {
                    ContentValues cv = new ContentValues();
                    cv.put(MediaStore.MediaColumns.DISPLAY_NAME, nom);
                    cv.put(MediaStore.MediaColumns.MIME_TYPE, mime);
                    boolean img = mime.startsWith("image");
                    cv.put(MediaStore.MediaColumns.RELATIVE_PATH, (img ? Environment.DIRECTORY_PICTURES : Environment.DIRECTORY_DOWNLOADS) + "/CML");
                    Uri dest = getContentResolver().insert(img ? MediaStore.Images.Media.EXTERNAL_CONTENT_URI : MediaStore.Downloads.EXTERNAL_CONTENT_URI, cv);
                    o = getContentResolver().openOutputStream(dest);
                } else {
                    File d = Environment.getExternalStoragePublicDirectory(Environment.DIRECTORY_DOWNLOADS);
                    d.mkdirs();
                    o = new FileOutputStream(new File(d, nom));
                }
                o.write(octets);
                o.close();
                runOnUiThread(() -> Toast.makeText(MainActivity.this, "Enregistré : " + nom, Toast.LENGTH_LONG).show());
            } catch (Exception e) {
                runOnUiThread(() -> Toast.makeText(MainActivity.this, "Enregistrement impossible", Toast.LENGTH_SHORT).show());
            }
        }

        @JavascriptInterface
        public void recharger() {
            runOnUiThread(() -> {
                horsLigne = false;
                web.loadUrl(SITE);
            });
        }
    }
}
