document.addEventListener('DOMContentLoaded', () => {
  const linkMap = {
    IT: '/country/IT/',
    US: '/country/US/',
    IR: '/country/IR/',
    CA: '/country/CA/',
    DE: '/country/DE/',   // Germany
    SE: '/country/SE/',   // Sweden
    FI: '/country/FI/',   // Finland
    FR: '/country/FR/',   // France
    ES: '/country/ES/',   // Spain
    PT: '/country/PT/',   // Portugal
    TR: '/country/TR/',   // Turkey
    AE: '/country/AE/',   // United Arab Emirates (UAE)
  };

  const obj = document.getElementById('world-map-object');
  if (!obj) return;

  obj.addEventListener('load', () => {
    const svgDoc = obj.contentDocument;

    // Set default fill and stroke for all countries
    svgDoc.querySelectorAll('path').forEach(p => {
      p.setAttribute('fill', '#065a60');
      p.setAttribute('stroke', '#2a9d8f');
      p.setAttribute('stroke-width', '0.5');
    });

    // Add interactivity
    Object.keys(linkMap).forEach(id => {
      const el = svgDoc.getElementById(id);
      if (!el) return;
      el.style.cursor = 'pointer';

      el.addEventListener('mouseover', () => {
        el.dataset.oldFill = el.getAttribute('fill');
        el.setAttribute('fill', '#fb5607');
      });

      el.addEventListener('mouseout', () =>
        el.setAttribute('fill', el.dataset.oldFill || '#fb5607')
      );

      el.addEventListener('click', () => {
        window.location.href = linkMap[id];
      });
    });

    // Enable zoom / pan controls using svg-pan-zoom
    if (window.svgPanZoom) {
      svgPanZoom(svgDoc.documentElement, {
        zoomEnabled: true,
        controlIconsEnabled: true,
        fit: true,
        center: true,
      });
    }
  });
});
      svgDoc.querySelectorAll('path[id]').forEach(el => {
        const code = el.id.toUpperCase();
        el.style.cursor = 'pointer';
        el.addEventListener('mouseover', () => {
          el.dataset.oldFill = el.getAttribute('fill');
          el.setAttribute('fill', '#fb5607');
        });
        el.addEventListener('mouseout', () =>
          el.setAttribute('fill', el.dataset.oldFill || '#fb5607')
        );
        el.addEventListener('click', () => {
          window.location.href = `/country/${code}/`;
        });
      }); // end forEach of all countries
          // Enable zoom / pan controls using svg-pan-zoom
    if (window.svgPanZoom) {
      svgPanZoom(svgDoc.documentElement, {
        zoomEnabled: true,
        controlIconsEnabled: true,
        fit: true,
        center: true
      });
    }
   
