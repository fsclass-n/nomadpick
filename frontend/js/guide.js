/* 활용 가이드 - 정적 콘텐츠 페이지 (공통 레이아웃만 적용) */
NP.renderLayout("guide");

/* 목차 칩: 부드러운 스크롤 (모션 최소화 설정 존중) */
if (!matchMedia("(prefers-reduced-motion: reduce)").matches) {
  document.querySelectorAll('.np-guide-toc a[href^="#"], .np-guide-cta a[href^="#"]').forEach((a) => {
    a.addEventListener("click", (e) => {
      const el = document.querySelector(a.getAttribute("href"));
      if (el) { e.preventDefault(); el.scrollIntoView({ behavior: "smooth" }); }
    });
  });
}
