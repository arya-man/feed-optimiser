/* @ds-bundle: {"format":4,"namespace":"MESHADesignSystem_4b9768","components":[{"name":"Button","sourcePath":"components/core/Button.jsx"},{"name":"GlassCard","sourcePath":"components/core/GlassCard.jsx"},{"name":"HeroLabelTabs","sourcePath":"components/core/HeroLabelTabs.jsx"},{"name":"MeshaMark","sourcePath":"components/core/MeshaMark.jsx"},{"name":"Nav","sourcePath":"components/core/Nav.jsx"}],"sourceHashes":{"components/core/Button.jsx":"91e545518a8f","components/core/GlassCard.jsx":"5559ce177cab","components/core/HeroLabelTabs.jsx":"03f6230fc3ed","components/core/MeshaMark.jsx":"b5d582a824f7","components/core/Nav.jsx":"9ef28629b916"},"inlinedExternals":[],"unexposedExports":[]} */

(() => {

const __ds_ns = (window.MESHADesignSystem_4b9768 = window.MESHADesignSystem_4b9768 || {});

const __ds_scope = {};

(__ds_ns.__errors = __ds_ns.__errors || []);

// components/core/Button.jsx
try { (() => {
function Button({
  children,
  variant = "primary",
  size = "md",
  disabled = false,
  onClick,
  type = "button",
  className = ""
}) {
  const base = {
    display: "inline-flex",
    alignItems: "center",
    justifyContent: "center",
    borderRadius: "9999px",
    fontFamily: "var(--font-sans)",
    fontWeight: 600,
    cursor: disabled ? "not-allowed" : "pointer",
    opacity: disabled ? 0.44 : 1,
    outline: "none",
    border: "none",
    position: "relative",
    isolation: "isolate",
    overflow: "hidden",
    transition: "background 0.18s ease, color 0.18s ease, border-color 0.18s ease",
    textDecoration: "none",
    whiteSpace: "nowrap"
  };
  const sizes = {
    sm: {
      minHeight: "2.25rem",
      padding: "0 0.85rem",
      fontSize: "0.82rem",
      letterSpacing: "0.06em"
    },
    md: {
      minHeight: "2.75rem",
      padding: "0 1.25rem",
      fontSize: "0.95rem",
      letterSpacing: "0.04em"
    },
    lg: {
      minHeight: "3.1rem",
      padding: "0 1.65rem",
      fontSize: "1.05rem",
      letterSpacing: "0.04em"
    },
    xl: {
      minHeight: "3.35rem",
      padding: "0 2rem",
      fontSize: "1.12rem",
      letterSpacing: "0.02em"
    }
  };
  const variants = {
    primary: {
      background: "var(--color-green)",
      color: "#000"
    },
    ghost: {
      background: "transparent",
      color: "var(--color-green)",
      border: "1px solid rgba(122,201,67,0.28)"
    },
    outline: {
      background: "rgba(255,255,255,0.025)",
      color: "rgba(255,255,255,0.78)",
      border: "1px solid rgba(255,255,255,0.08)"
    }
  };
  const style = {
    ...base,
    ...sizes[size],
    ...variants[variant]
  };
  return React.createElement("button", {
    style,
    disabled,
    onClick,
    type,
    className: `invest-shimmer-button ${className}`
  }, React.createElement("span", {
    style: {
      position: "relative",
      zIndex: 1
    }
  }, children));
}
Object.assign(__ds_scope, { Button });
})(); } catch (e) { __ds_ns.__errors.push({ path: "components/core/Button.jsx", error: String((e && e.message) || e) }); }

// components/core/GlassCard.jsx
try { (() => {
function GlassCard({
  children,
  variant = "story",
  radius = "1.25rem",
  padding = "1.5rem",
  className = "",
  style: extraStyle = {}
}) {
  const variantClass = {
    story: "story-glass",
    cinema: "cinema-glass",
    liquid: "liquid-glass",
    "liquid-strong": "liquid-glass-strong",
    nav: "cinema-glass-nav"
  }[variant] || "story-glass";
  const style = {
    borderRadius: radius,
    padding,
    ...extraStyle
  };
  return React.createElement("div", {
    className: `${variantClass} ${className}`,
    style
  }, children);
}
Object.assign(__ds_scope, { GlassCard });
})(); } catch (e) { __ds_ns.__errors.push({ path: "components/core/GlassCard.jsx", error: String((e && e.message) || e) }); }

// components/core/HeroLabelTabs.jsx
try { (() => {
const DEFAULT_LABELS = ["Genetics", "Breeding", "Genomics", "Technology"];
function HeroLabelTabs({
  labels = DEFAULT_LABELS,
  className = ""
}) {
  const wrap = {
    display: "grid",
    gridTemplateColumns: "repeat(2, 1fr)",
    gap: "1rem 1.25rem",
    width: "min(92vw, 760px)",
    margin: "0 auto",
    justifyItems: "center"
  };
  const tab = {
    display: "inline-flex",
    flexDirection: "column",
    alignItems: "center",
    justifyContent: "center",
    gap: "0.5rem",
    padding: "0 0.25rem",
    minHeight: "2.75rem",
    fontFamily: "var(--font-sans)",
    fontSize: "1rem",
    fontWeight: 500,
    letterSpacing: "0.12em",
    color: "rgba(122,201,67,0.9)",
    textAlign: "center"
  };
  const rule = {
    display: "block",
    height: "1px",
    width: "2.5rem",
    background: "rgba(122,201,67,0.55)"
  };
  return React.createElement("div", {
    style: wrap,
    className
  }, ...labels.map(label => React.createElement("span", {
    key: label,
    style: tab
  }, React.createElement("span", null, label), React.createElement("span", {
    style: rule,
    "aria-hidden": "true"
  }))));
}
Object.assign(__ds_scope, { HeroLabelTabs });
})(); } catch (e) { __ds_ns.__errors.push({ path: "components/core/HeroLabelTabs.jsx", error: String((e && e.message) || e) }); }

// components/core/MeshaMark.jsx
try { (() => {
function MeshaMark({
  compact = false,
  className = ""
}) {
  const wrap = {
    display: "inline-flex",
    alignItems: "center",
    gap: "0.75rem"
  };
  const glyph = {
    display: "grid",
    height: "2.25rem",
    width: "2.25rem",
    placeItems: "center",
    borderRadius: "9999px",
    border: "1px solid rgba(122,201,67,0.28)",
    background: "rgba(122,201,67,0.08)",
    fontFamily: "var(--font-serif)",
    fontSize: "1.5rem",
    lineHeight: 1,
    color: "var(--color-green)",
    boxShadow: "0 0 48px rgba(122,201,67,0.16)",
    flexShrink: 0,
    userSelect: "none"
  };
  const wordmark = {
    fontFamily: "var(--font-sans)",
    fontSize: "0.72rem",
    fontWeight: 600,
    letterSpacing: "0.28em",
    textTransform: "uppercase",
    color: "rgba(255,255,255,0.86)"
  };
  return React.createElement("div", {
    style: wrap,
    "aria-label": "MESHA",
    className
  }, React.createElement("span", {
    style: glyph
  }, "मे"), !compact && React.createElement("span", {
    style: wordmark
  }, "MESHA"));
}
Object.assign(__ds_scope, { MeshaMark });
})(); } catch (e) { __ds_ns.__errors.push({ path: "components/core/MeshaMark.jsx", error: String((e && e.message) || e) }); }

// components/core/Nav.jsx
try { (() => {
const DEFAULT_LINKS = [{
  label: "Story",
  href: "/"
}, {
  label: "Our Parks",
  href: "/parks"
}, {
  label: "Technology",
  href: "/technology"
}, {
  label: "Who We Are",
  href: "/about"
}];
function Nav({
  links = DEFAULT_LINKS,
  currentPath = "/",
  onInvestClick,
  className = ""
}) {
  const [open, setOpen] = React.useState(false);
  const header = {
    position: "fixed",
    top: 0,
    left: 0,
    right: 0,
    zIndex: 50,
    padding: "1rem 1.25rem"
  };
  const bar = {
    display: "flex",
    alignItems: "center",
    justifyContent: "space-between",
    height: "3.25rem",
    maxWidth: "56rem",
    margin: "0 auto",
    padding: "0 0.75rem",
    borderRadius: "9999px"
  };
  const linkBase = {
    position: "relative",
    padding: "0.75rem 0.25rem",
    fontFamily: "var(--font-sans)",
    fontSize: "0.72rem",
    fontWeight: 600,
    letterSpacing: "0.22em",
    textTransform: "uppercase",
    textDecoration: "none",
    transition: "color 0.18s ease",
    display: "inline-flex",
    flexDirection: "column",
    alignItems: "center",
    gap: "0.2rem"
  };
  const investBtn = {
    display: "inline-flex",
    alignItems: "center",
    justifyContent: "center",
    minHeight: "2.75rem",
    padding: "0 1rem",
    borderRadius: "9999px",
    background: "var(--color-green)",
    color: "#000",
    fontFamily: "var(--font-sans)",
    fontSize: "0.875rem",
    fontWeight: 600,
    border: "none",
    cursor: "pointer",
    transition: "background 0.18s ease"
  };
  return React.createElement("header", {
    style: header,
    className
  }, React.createElement("nav", {
    className: "cinema-glass-nav",
    style: bar
  },
  // Logo
  React.createElement(MeshaMark, null),
  // Desktop links
  React.createElement("div", {
    style: {
      display: "flex",
      alignItems: "center",
      gap: "2.5rem"
    }
  }, ...links.map(({
    label,
    href
  }) => {
    const active = currentPath === href;
    return React.createElement("a", {
      key: href,
      href,
      style: {
        ...linkBase,
        color: active ? "#fff" : "rgba(255,255,255,0.58)"
      }
    }, React.createElement("span", null, label), React.createElement("span", {
      "aria-hidden": "true",
      style: {
        position: "absolute",
        bottom: "0.25rem",
        left: 0,
        height: "1px",
        width: "100%",
        background: active ? "rgba(122,201,67,0.72)" : "transparent",
        transformOrigin: "center",
        transform: active ? "scaleX(1)" : "scaleX(0)",
        transition: "transform 0.3s ease"
      }
    }));
  })),
  // Invest button
  React.createElement("button", {
    className: "invest-shimmer-button",
    style: investBtn,
    onClick: onInvestClick,
    type: "button"
  }, React.createElement("span", {
    style: {
      position: "relative",
      zIndex: 1
    }
  }, "Investors"))));
}
Object.assign(__ds_scope, { Nav });
})(); } catch (e) { __ds_ns.__errors.push({ path: "components/core/Nav.jsx", error: String((e && e.message) || e) }); }

__ds_ns.Button = __ds_scope.Button;

__ds_ns.GlassCard = __ds_scope.GlassCard;

__ds_ns.HeroLabelTabs = __ds_scope.HeroLabelTabs;

__ds_ns.MeshaMark = __ds_scope.MeshaMark;

__ds_ns.Nav = __ds_scope.Nav;

})();
