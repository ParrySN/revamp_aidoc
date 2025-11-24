// aidoc/static/js/lesion_upload.js

function previewLesionImage(input, name) {
  const file = input.files[0];
  if (!file) return;

  // reset banner ทุกครั้ง
  resetQualityBanner(name);

  if (!file.type.match("image.*")) {
    alert("กรุณาอัปโหลดไฟล์รูปภาพเท่านั้น");
    input.value = "";
    return;
  }

  if (file.size > 10 * 1024 * 1024) {
    alert("ไฟล์ต้องมีขนาดไม่เกิน 10MB");
    input.value = "";
    return;
  }

  const reader = new FileReader();
  reader.onload = function (e) {
    const img = document.getElementById(name + "_preview_img");
    const preview = document.getElementById(name + "_preview");
    const box = document.getElementById(name + "_upload_box");

    img.src = e.target.result;
    preview.style.display = "block";
    box.style.display = "none";

    // หลังจากแสดง preview แล้ว -> ส่งไปเช็ค quality
    checkImageQuality(name, file);
  };
  reader.readAsDataURL(file);
}

function removeLesionImage(name) {
  const input = document.getElementById(name);
  const img = document.getElementById(name + "_preview_img");
  const preview = document.getElementById(name + "_preview");
  const box = document.getElementById(name + "_upload_box");

  if (input) input.value = "";
  if (img) img.src = "";
  if (preview) preview.style.display = "none";
  if (box) box.style.display = "block";

  resetQualityBanner(name);
}

// ====== IMAGE QUALITY ======

async function checkImageQuality(name, file) {
  const banner = document.getElementById(name + "_quality_banner");
  const textEl = document.getElementById(name + "_quality_text");

  if (!banner || !textEl) return;

  // แสดงสถานะกำลังตรวจ
  banner.style.display = "block";
  banner.className = "quality-banner quality-banner--loading";
  textEl.textContent = "กำลังตรวจสอบคุณภาพภาพ...";

  const formData = new FormData();
  formData.append("image", file);

  try {
    const resp = await fetch("/api/v1/image-quality/check", {
      method: "POST",
      body: formData
    });

    if (!resp.ok) {
      throw new Error("HTTP " + resp.status);
    }

    const data = await resp.json();
    updateQualityBanner(name, data);
  } catch (err) {
    console.error("Image quality error:", err);
    banner.className = "quality-banner quality-banner--error";
    textEl.textContent = "ไม่สามารถตรวจสอบคุณภาพภาพได้ กรุณาลองใหม่อีกครั้ง";
  }
}

function updateQualityBanner(name, result) {
  const banner = document.getElementById(name + "_quality_banner");
  const textEl = document.getElementById(name + "_quality_text");
  if (!banner || !textEl) return;

  if (!result || result.success === false) {
    banner.className = "quality-banner quality-banner--error";
    textEl.textContent = result && result.error
      ? "Error: " + result.error
      : "ไม่สามารถตรวจสอบคุณภาพภาพได้";
    return;
  }

  // สมมติว่า image_checker คืนโครงแบบนี้:
  // { success: true, quality: { is_acceptable, message, blur_score, ... } }
  const q = result.quality || {};
  const acceptable = !!q.is_acceptable;

  if (acceptable) {
    banner.className = "quality-banner quality-banner--ok";
    textEl.textContent = q.message || "คุณภาพภาพเหมาะสมสำหรับการประเมินเบื้องต้น ✅";
  } else {
    banner.className = "quality-banner quality-banner--warn";
    textEl.textContent = q.message || "คุณภาพภาพอาจไม่เหมาะสม แนะนำให้ถ่ายใหม่ ❗";
  }
}

function resetQualityBanner(name) {
  const banner = document.getElementById(name + "_quality_banner");
  const textEl = document.getElementById(name + "_quality_text");
  if (!banner || !textEl) return;

  banner.style.display = "none";
  banner.className = "quality-banner";
  textEl.textContent = "";
}
