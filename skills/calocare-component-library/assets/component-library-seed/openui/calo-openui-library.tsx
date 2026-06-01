import React from "react";
import { z } from "zod";
import { createLibrary, defineComponent } from "@openuidev/react-lang";

const childrenSchema = z.array(z.any()).optional();

const screenKindSchema = z.enum(["onboarding", "app", "detail", "sheet"]);
const buttonVariantSchema = z.enum(["primary", "green", "outline", "ghost"]);
const selectionStateSchema = z.enum(["default", "selected", "disabled"]);
const progressKindSchema = z.enum(["step", "macro", "task", "ring", "donut"]);
const pickerKindSchema = z.enum(["birthdate-wheel", "single-date-wheel", "time-wheel", "range-fields", "week-strip"]);

function cx(...names: Array<string | false | undefined>) {
  return names.filter(Boolean).join(" ");
}

export const CaloScreen = defineComponent({
  name: "CaloScreen",
  description: "Fixed CaloCare mobile canvas. Use for every generated screen root.",
  schema: z.object({
    kind: screenKindSchema,
    title: z.string().optional(),
    children: childrenSchema,
  }),
  render: ({ kind, children }) => (
    <main className={cx("cc-screen", kind !== "onboarding" && "cc-screen--app")}>{children}</main>
  ),
});

export const StatusBar = defineComponent({
  name: "StatusBar",
  description: "iOS-style status bar used on onboarding and app screens.",
  schema: z.object({
    time: z.string().default("9:41"),
  }),
  render: ({ time }) => (
    <div className="cc-status-bar" aria-hidden="true">
      <div className="cc-status-time">{time}</div>
      <div className="cc-status-icons">
        <div className="cc-signal"><span /><span /><span /><span /></div>
        <div className="cc-wifi"><i /></div>
        <div className="cc-battery" />
      </div>
    </div>
  ),
});

export const NavProgress = defineComponent({
  name: "NavProgress",
  description: "Onboarding back button plus progress bar.",
  schema: z.object({
    valuePx: z.number().min(0).max(132),
  }),
  render: ({ valuePx }) => (
    <div className="cc-nav-progress">
      <button className="cc-back" aria-label="Back">&lt;</button>
      <div className="cc-progress" style={{ "--cc-progress-value": `${valuePx}px` } as React.CSSProperties}>
        <span />
      </div>
    </div>
  ),
});

export const OnboardingTitle = defineComponent({
  name: "OnboardingTitle",
  description: "Manual-line onboarding title. Use lines array instead of relying on browser wrapping.",
  schema: z.object({
    lines: z.array(z.string()).min(1),
    highlight: z.string().optional(),
  }),
  render: ({ lines, highlight }) => (
    <h1 className="cc-onboarding-title">
      {lines.map((line, index) => {
        if (!highlight || !line.includes(highlight)) return <span key={index}>{line}</span>;
        const [before, after] = line.split(highlight);
        return <span key={index}>{before}<em>{highlight}</em>{after}</span>;
      })}
    </h1>
  ),
});

export const PrimaryButton = defineComponent({
  name: "PrimaryButton",
  description: "CaloCare primary, green, outline, or ghost button.",
  schema: z.object({
    label: z.string(),
    variant: buttonVariantSchema.default("primary"),
  }),
  render: ({ label, variant }) => (
    <button className={cx("cc-button", variant === "primary" && "cc-button--primary", variant === "green" && "cc-button--green", variant === "outline" && "cc-button--outline", variant === "ghost" && "cc-button--ghost")}>{label}</button>
  ),
});

export const SearchField = defineComponent({
  name: "SearchField",
  description: "Search entry with default and active states.",
  schema: z.object({
    value: z.string(),
    active: z.boolean().default(false),
  }),
  render: ({ value, active }) => (
    <div className={cx("cc-search-field", active && "is-active")}>
      <span aria-hidden="true">Search</span>&nbsp;&nbsp;{value}
    </div>
  ),
});

export const TextSwitchTabs = defineComponent({
  name: "TextSwitchTabs",
  description: "Text list switch tabs for search/list categories.",
  schema: z.object({
    items: z.array(z.string()).min(2),
    activeIndex: z.number().min(0).default(0),
  }),
  render: ({ items, activeIndex }) => (
    <div className="cc-segment">
      {items.map((item, index) => (
        <React.Fragment key={item}>
          {index > 0 && <span>|</span>}
          <span className={cx("cc-segment-item", index === activeIndex && "is-active")}>{item}</span>
        </React.Fragment>
      ))}
    </div>
  ),
});

export const ChoiceCard = defineComponent({
  name: "ChoiceCard",
  description: "Onboarding choice card with optional selected state.",
  schema: z.object({
    label: z.string(),
    state: selectionStateSchema.default("default"),
    iconKind: z.enum(["male", "female", "flower", "badge"]).default("badge"),
  }),
  render: ({ label, state, iconKind }) => (
    <div className={cx("cc-choice-card", state === "selected" && "is-selected")}>
      <span className="cc-mbe-avatar">{iconKind}</span>
      {label}
      {state === "selected" && <span className="cc-check">check</span>}
    </div>
  ),
});

export const OptionList = defineComponent({
  name: "OptionList",
  description: "Onboarding option-list rows. Use for compact selected/unselected choices.",
  schema: z.object({
    labels: z.array(z.string()).min(1),
    selectedIndex: z.number().min(0).default(0),
  }),
  render: ({ labels, selectedIndex }) => (
    <div className="cc-option-list-stack">
      {labels.map((label, index) => (
        <div key={label} className={cx("cc-option-list-card", index === selectedIndex && "is-selected")}>
          <span className="cc-option-list-icon">icon</span>
          {label}
          {index === selectedIndex && <span className="cc-check">check</span>}
        </div>
      ))}
    </div>
  ),
});

export const FoodRow = defineComponent({
  name: "FoodRow",
  description: "Food list row with thumbnail, title, meta, and optional right action.",
  schema: z.object({
    title: z.string(),
    meta: z.string(),
    photoKind: z.enum(["egg", "beef", "custom"]).default("egg"),
    action: z.enum(["add", "check", "chevron", "none"]).default("add"),
  }),
  render: ({ title, meta, photoKind, action }) => (
    <div className="cc-food-row">
      <div className={cx("cc-food-thumb", photoKind === "egg" && "photo-egg", photoKind === "beef" && "photo-beef")} />
      <div>
        <div className="cc-food-title">{title}</div>
        <div className="cc-food-meta">{meta}</div>
      </div>
      {action !== "none" && <button className={cx("cc-circle-action", action === "check" && "is-selected")}>{action === "chevron" ? ">" : action === "check" ? "check" : "+"}</button>}
    </div>
  ),
});

export const MealCard = defineComponent({
  name: "MealCard",
  description: "Home Food Intake meal card. Do not use for Meal Plan timeline cards.",
  schema: z.object({
    title: z.string(),
    rows: z.array(z.object({ title: z.string(), meta: z.string(), calories: z.string() })).min(1),
  }),
  render: ({ title, rows }) => (
    <section className="cc-meal-card cc-meal-card--home">
      <div className="cc-meal-head">
        <div className="cc-meal-title"><span className="cc-meal-section-icon">meal</span>{title}</div>
        <button className="cc-log-button">+ Log</button>
      </div>
      {rows.map((row) => (
        <div className="cc-food-row" key={`${title}-${row.title}`}>
          <div className="cc-food-thumb photo-egg" />
          <div><div className="cc-food-title">{row.title}</div><div className="cc-food-meta">{row.meta}</div></div>
          <strong style={{ marginLeft: "auto" }}>{row.calories}</strong>
        </div>
      ))}
    </section>
  ),
});

export const QuickLogGrid = defineComponent({
  name: "QuickLogGrid",
  description: "Four quick-log action tiles from the search page.",
  schema: z.object({
    showAiBadge: z.boolean().default(true),
  }),
  render: ({ showAiBadge }) => (
    <div className="cc-action-tile-row">
      <div className="cc-action-tile cc-action-tile--scan">{showAiBadge && <span className="cc-ai-badge">AI</span>}<span>Scan<br />Food</span></div>
      <div className="cc-action-tile cc-action-tile--barcode"><span>Barcode<br />Scan</span></div>
      <div className="cc-action-tile cc-action-tile--say"><span>Say<br />Food</span></div>
      <div className="cc-action-tile cc-action-tile--quick"><span>Quick<br />Log</span></div>
    </div>
  ),
});

export const ProgressIndicator = defineComponent({
  name: "ProgressIndicator",
  description: "Unified progress indicator: step, macro, task, ring, or donut.",
  schema: z.object({
    kind: progressKindSchema,
    label: z.string().optional(),
    value: z.number().min(0).max(100),
    meta: z.string().optional(),
  }),
  render: ({ kind, label, value, meta }) => {
    if (kind === "ring") return <div className="cc-progress-ring" style={{ "--cc-progress-ring-value": `${value}%` } as React.CSSProperties}><span>{value}%</span></div>;
    if (kind === "donut") return <div className="cc-calorie-donut"><strong>{value}</strong><span>{meta ?? "cal"}</span></div>;
    if (kind === "macro") {
      return <div className="cc-macro" style={{ "--cc-macro-value": `${value}%` } as React.CSSProperties}><span className="cc-macro-icon" /><strong>{label}</strong><span>{meta}</span><div className="cc-macro-track"><span className="cc-macro-fill" /></div></div>;
    }
    return <div className="cc-progress-line" style={{ "--cc-progress-line-value": `${value}%` } as React.CSSProperties}><span /></div>;
  },
});

export const DateTimePicker = defineComponent({
  name: "DateTimePicker",
  description: "Date/time selector family: wheel, range fields, or week strip.",
  schema: z.object({
    kind: pickerKindSchema,
    selected: z.string(),
  }),
  render: ({ kind, selected }) => {
    if (kind === "week-strip") {
      return (
        <div className="cc-calendar-strip cc-calendar-strip--compact">
          {["11", "12", "13", "14", "15", "16", "17"].map((day, index) => (
            <div key={day} className={cx("cc-calendar-day", index === 1 && "is-selected")}>{index === 1 ? "Today" : ["S", "M", "T", "W", "T", "F", "S"][index]}<span>{day}</span></div>
          ))}
        </div>
      );
    }
    if (kind === "range-fields") {
      return <div className="cc-date-range-card"><div className="cc-date-range-row is-active"><span className="cc-date-range-label">Copy from</span><strong className="cc-date-range-value">{selected}</strong></div><div className="cc-date-range-row"><span className="cc-date-range-label">To</span><strong className="cc-date-range-value">Tomorrow</strong></div></div>;
    }
    return <div className="cc-wheel-picker cc-wheel-picker--compact"><div className="cc-wheel-selection" /><div className="cc-wheel-column"><div className="cc-wheel-item is-near">Previous</div><div className="cc-wheel-item is-selected">{selected}</div><div className="cc-wheel-item is-near">Next</div></div></div>;
  },
});

export const EmptyState = defineComponent({
  name: "EmptyState",
  description: "Upper illustration plus title and body empty-state structure.",
  schema: z.object({
    title: z.string(),
    body: z.string(),
  }),
  render: ({ title, body }) => (
    <div className="cc-empty-state">
      <div className="cc-empty-illustration" />
      <h3 className="cc-empty-title">{title}</h3>
      <p className="cc-empty-copy">{body}</p>
    </div>
  ),
});

export const AnalyticsChartCard = defineComponent({
  name: "AnalyticsChartCard",
  description: "Progress analytics chart card: range segment, KPI row, and line chart.",
  schema: z.object({
    activeRange: z.enum(["M", "3M", "6M", "Y", "All"]).default("M"),
    current: z.string(),
    start: z.string(),
    change: z.string(),
  }),
  render: ({ activeRange, current, start, change }) => (
    <section className="cc-card">
      <div className="cc-range-segment">
        {["M", "3M", "6M", "Y", "All"].map((item) => <span key={item} className={cx("cc-range-segment-item", item === activeRange && "is-active")}>{item}</span>)}
      </div>
      <div className="cc-weight-kpi-row">
        <div className="cc-weight-kpi"><strong>{current}</strong><small>Current</small></div>
        <div className="cc-weight-kpi"><strong>{start}</strong><small>Start</small></div>
        <div className="cc-weight-kpi" style={{ color: "var(--cc-green)" }}><strong>{change}</strong><small>Change</small></div>
      </div>
      <div className="cc-line-chart"><div className="cc-chart-grid" /><div className="cc-goal-line"><span>Goal</span></div></div>
    </section>
  ),
});

export const CaloCareLibrary = createLibrary([
  CaloScreen,
  StatusBar,
  NavProgress,
  OnboardingTitle,
  PrimaryButton,
  SearchField,
  TextSwitchTabs,
  ChoiceCard,
  OptionList,
  FoodRow,
  MealCard,
  QuickLogGrid,
  ProgressIndicator,
  DateTimePicker,
  EmptyState,
  AnalyticsChartCard,
]);
