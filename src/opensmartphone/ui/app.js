"use strict";
const $ = id => document.getElementById(id);
let currentTab = "catalog";

function esc(value) {
  return String(value == null ? "" : value).replace(/[&<>"']/g, function (c) {
    return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c];
  });
}
function safeLink(value) {
  try {
    const url = new URL(value);
    return url.protocol === "https:" ? url.href : "#";
  } catch (_) { return "#"; }
}
async function api(path, options) {
  const opts = options || {};
  const response = await fetch(path, {
    method: opts.method || "GET",
    headers: {"Content-Type":"application/json"},
    body: opts.body,
    cache: "no-store"
  });
  const data = await response.json().catch(function () { return {error:"استجابة غير صالحة"}; });
  if (!response.ok) throw new Error(data.error || ("HTTP " + response.status));
  return data;
}
function setTab(tab) {
  currentTab = tab;
  document.querySelectorAll(".tab").forEach(function (button) {
    button.setAttribute("aria-selected", String(button.dataset.tab === tab));
  });
  $("catalogView").classList.toggle("hidden", tab !== "catalog");
  $("downloadsView").classList.toggle("hidden", tab !== "downloads");
  if (tab === "downloads") loadDownloads();
}
async function loadCatalog() {
  try {
    const query = encodeURIComponent($("search").value);
    const category = encodeURIComponent($("category").value);
    const data = await api("/api/resources?q=" + query + "&category=" + category);
    $("connection").textContent = "متصل بالخدمة المحلية";
    $("resultCount").textContent = data.items.length + " مشروع";
    $("catalog").innerHTML = data.items.length ? data.items.map(function (item) {
      return '<article class="card"><div class="cardtop"><h3>' + esc(item.name) +
        '</h3><span class="pill">' + esc(item.category) + '</span></div><div class="desc">' +
        esc(item.purpose) + '</div><div class="muted">' + esc((item.platform || []).join(" · ")) +
        ' · ' + esc(item.kind) + '</div><div class="warning">' + esc(item.size_warning) +
        '<br>' + esc(item.license_status) + '</div><div class="actions"><button data-info="' +
        esc(item.id) + '">التفاصيل</button><button class="primary" data-download="' +
        esc(item.id) + '">تنزيل المصدر</button></div></article>';
    }).join("") : '<div class="empty">لا توجد نتائج مطابقة.</div>';
    const select = $("category");
    if (select.options.length === 1) {
      data.categories.forEach(function (categoryName) {
        select.add(new Option(categoryName, categoryName));
      });
    }
  } catch (error) {
    $("connection").textContent = "الخدمة غير متاحة";
    $("catalog").innerHTML = '<div class="empty">' + esc(error.message) +
      '<br>شغّل خدمة Open Source Hub على الجهاز.</div>';
  }
}
async function startDownload(resourceId) {
  try {
    setTab("downloads");
    const job = await api("/api/downloads", {
      method:"POST", body:JSON.stringify({resource_id:resourceId})
    });
    renderJob(job);
    pollJob(job.id);
  } catch (error) { alert(error.message); }
}
function renderJob(job) {
  let node = document.querySelector('[data-job="' + job.id + '"]');
  if (!node) {
    node = document.createElement("div");
    node.className = "card";
    node.dataset.job = job.id;
    $("downloads").prepend(node);
  }
  let action = "";
  if (job.status === "queued" || job.status === "downloading") {
    action = '<button class="danger" data-cancel="' + esc(job.id) + '">إلغاء التنزيل</button>';
  } else if (job.status === "complete") {
    action = '<span class="pill">اكتمل تنزيل المصدر</span>';
  } else {
    action = '<span class="muted">' + esc(job.message) + '</span>';
  }
  node.innerHTML = '<div class="downloadrow"><div class="grow"><b>' + esc(job.name) +
    '</b><div class="muted">' + esc(job.message) + ' · ' + esc(job.status) +
    '</div></div><b>' + Number(job.progress || 0) + '%</b></div><div class="bar"><span style="width:' +
    Math.max(0, Math.min(100, Number(job.progress || 0))) + '%"></span></div>' + action;
}
async function pollJob(jobId) {
  try {
    const job = await api("/api/jobs/" + encodeURIComponent(jobId));
    renderJob(job);
    if (job.status === "queued" || job.status === "downloading") {
      window.setTimeout(function () { pollJob(jobId); }, 1200);
    } else {
      loadDownloads();
    }
  } catch (error) { console.warn(error); }
}
function formatBytes(value) {
  let amount = Number(value || 0);
  if (amount < 1024) return amount + " B";
  const units = ["KB","MB","GB","TB"];
  let index = -1;
  do { amount /= 1024; index++; } while (amount >= 1024 && index < units.length - 1);
  return amount.toFixed(1) + " " + units[index];
}
async function loadDownloads() {
  try {
    const data = await api("/api/downloads");
    const storage = data.storage;
    const used = storage.total_bytes - storage.free_bytes;
    const percent = storage.total_bytes ? Math.round(used / storage.total_bytes * 100) : 0;
    $("storage").innerHTML = '<div><b>مساحة التخزين</b> <span class="muted">' +
      formatBytes(used) + ' مستخدم · ' + formatBytes(storage.free_bytes) +
      ' متاح</span></div><div class="bar"><span style="width:' + percent +
      '%"></span></div><div class="muted">' + esc(storage.root) + '</div>';
    const rows = data.items.map(function (item) {
      return '<article class="card" style="margin-bottom:10px"><div class="cardtop"><h3>' +
        esc(item.name) + '</h3><span class="pill">' + formatBytes(item.size_bytes) +
        '</span></div><p class="kv">Commit: <b>' + esc(item.commit || "غير متاح") +
        '</b></p><p class="kv">' + esc(item.license_status) + '</p><p class="kv">' +
        esc(item.path) + '</p><div class="actions"><button data-provenance="' +
        esc(item.id) + '">سجل المصدر</button><button class="danger" data-delete="' +
        esc(item.id) + '">حذف النسخة</button></div></article>';
    });
    const activeJobs = Array.from(document.querySelectorAll("[data-job]"));
    $("downloads").innerHTML = rows.length ? rows.join("") :
      '<div class="empty">لا توجد تنزيلات مكتملة. ابدأ من تبويب استكشاف.</div>';
    activeJobs.forEach(function (node) { $("downloads").prepend(node); });
  } catch (error) { $("storage").textContent = error.message; }
}
async function showInfo(resourceId) {
  try {
    const data = await api("/api/resources");
    const item = data.items.find(function (row) { return row.id === resourceId; });
    if (!item) return;
    $("modalBody").innerHTML = '<h2>' + esc(item.name) + '</h2><p>' +
      esc(item.purpose) + '</p><p class="kv">التصنيف: <b>' + esc(item.category) +
      '</b></p><p class="kv">المنصات: <b>' + esc((item.platform || []).join(", ")) +
      '</b></p><p class="kv">حالة الترخيص: <b>' + esc(item.license_status) +
      '</b></p><p class="kv">تحذير الحجم: <b>' + esc(item.size_warning) +
      '</b></p><p><a href="' + esc(safeLink(item.project_page)) +
      '" target="_blank" rel="noopener noreferrer">صفحة المشروع الرسمية</a></p>' +
      '<p class="muted">قبل إعادة الاستخدام راجع LICENSE وملفات NOTICE والاعتماديات وإصدار المصدر.</p>';
    $("modal").classList.remove("hidden");
  } catch (error) { alert(error.message); }
}
async function showProvenance(resourceId) {
  try {
    const data = await api("/api/downloads");
    const item = data.items.find(function (row) { return row.id === resourceId; });
    if (!item) return;
    $("modalBody").innerHTML = '<h2>سجل مصدر ' + esc(item.name) +
      '</h2><p>Commit: <b>' + esc(item.commit || "غير متاح") +
      '</b></p><p class="kv">المسار: ' + esc(item.path) +
      '</p><p class="muted">راجع ملف OPENSOURCE_HUB_PROVENANCE.json داخل مجلد التنزيل لمعرفة عنوان المصدر وطريقة التنزيل وتحذير الترخيص.</p>';
    $("modal").classList.remove("hidden");
  } catch (error) { alert(error.message); }
}
$("catalog").addEventListener("click", function (event) {
  const info = event.target.closest("[data-info]");
  const download = event.target.closest("[data-download]");
  if (info) showInfo(info.dataset.info);
  if (download) startDownload(download.dataset.download);
});
$("downloads").addEventListener("click", async function (event) {
  const cancel = event.target.closest("[data-cancel]");
  const remove = event.target.closest("[data-delete]");
  const provenance = event.target.closest("[data-provenance]");
  if (cancel) {
    try {
      const job = await api("/api/jobs/" + encodeURIComponent(cancel.dataset.cancel) + "/cancel",
        {method:"POST", body:"{}"});
      renderJob(job);
    } catch (error) { alert(error.message); }
  }
  if (remove && confirm("هل تريد حذف نسخة المصدر المحلية؟ لن يؤثر ذلك على المستودع الأصلي.")) {
    try {
      await api("/api/downloads/" + encodeURIComponent(remove.dataset.delete), {method:"DELETE"});
      loadDownloads();
    } catch (error) { alert(error.message); }
  }
  if (provenance) showProvenance(provenance.dataset.provenance);
});
document.querySelectorAll(".tab").forEach(function (button) {
  button.addEventListener("click", function () { setTab(button.dataset.tab); });
});
$("search").addEventListener("input", function () {
  window.clearTimeout(window.searchTimer);
  window.searchTimer = window.setTimeout(loadCatalog, 220);
});
$("category").addEventListener("change", loadCatalog);
$("refreshDownloads").addEventListener("click", loadDownloads);
$("closeModal").addEventListener("click", function () { $("modal").classList.add("hidden"); });
$("modal").addEventListener("click", function (event) {
  if (event.target === $("modal")) $("modal").classList.add("hidden");
});
loadCatalog();
loadDownloads();
