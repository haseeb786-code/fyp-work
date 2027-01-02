const paths: Record<string, string> = {
  guardian: "M3 10 12 3l9 7v10H3z M9 20v-7h6v7",
  patient: "M12 21 3.8 13C-2 5 7 1 12 7c5-6 14-2 8.2 6z",
  coordinator: "M4 5h16v16H4z M4 10h16 M8 3v4 M16 3v4 M8 14h2 M14 14h2 M8 17h2",
  clinician:
    "M5 3H3v5a5 5 0 0 0 10 0V3h-2 M8 13v2a6 6 0 0 0 12 0v-2 M20 13a2 2 0 1 1 0-4 2 2 0 1 1 0 4",
  therapist: "M3 19h18 M5 15v-4 M11 15V5 M17 15V8",
  admin: "M12 2 3 6v6q1 6 9 10 8-4 9-10V6z M8 12l3 3 5-6",
  people:
    "M9 12a4 4 0 1 0 0-8 4 4 0 1 0 0 8 M2 21a7 7 0 0 1 14 0 M16 5q6 3 0 6 M18 14q4 1 4 6",
  file: "M5 3h9l5 5v13H5z M14 3v6h5 M9 13h6 M9 17h4",
  ai: "M10 4q1 8 8 9-7 1-8 9-1-8-8-9 7-1 8-9 M19 2v6 M16 5h6",
  arrow: "M4 12h16 M14 6l6 6-6 6",
  reset: "M3 5v6h6 M3 11a9 9 0 1 1 2 7",
  plus: "M5 12h14 M12 5v14",
  gear: "M3 7h4m4 0h10M3 17h10m4 0h4 M9 5a2 2 0 1 0 0 4 2 2 0 1 0 0-4 M15 15a2 2 0 1 0 0 4 2 2 0 1 0 0-4",
};
export function Icon({ name }: { name: string }) {
  return (
    <svg
      aria-hidden="true"
      width="21"
      height="21"
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="1.8"
      strokeLinecap="round"
      strokeLinejoin="round"
    >
      <path d={paths[name] || paths.file} />
    </svg>
  );
}
export function Logo() {
  return (
    <svg aria-hidden="true" width="38" height="38" viewBox="0 0 40 40">
      <path
        fill="#5b4bd7"
        d="M20 37C14 31 1 22 1 13 1 1 14 0 20 8 26 0 39 1 39 13c0 9-13 18-19 24"
      />
      <path fill="#46d4b0" d="M20 37C16 23 24 12 39 12q1 9-19 25" />
      <path
        stroke="white"
        strokeWidth="3.8"
        strokeLinecap="round"
        d="M20 13v12m-6-6h12"
      />
    </svg>
  );
}
export function Landscape() {
  return (
    <svg
      className="landscape"
      viewBox="0 0 540 196"
      preserveAspectRatio="xMaxYMax meet"
      aria-hidden="true"
    >
      <defs>
        <linearGradient id="mist">
          <stop stopColor="#eeebff" />
          <stop offset="1" stopColor="#bfc0fb" />
        </linearGradient>
      </defs>
      <circle cx="340" cy="86" r="48" fill="#ffcf80" />
      <circle cx="340" cy="86" r="58" fill="none" stroke="#fff" opacity=".64" />
      <path
        fill="white"
        opacity=".82"
        d="M129 67q5-11 19-10 9-25 34-9 11-2 16 9 16 0 18 10z M397 46q4-10 16-9 14-23 36 0 13 0 17 9z"
      />
      <path
        stroke="#5045a6"
        strokeWidth="2"
        strokeLinecap="round"
        d="M227 36q6-2 10 5 4-8 11-8m-42 16q6-1 8 4 4-6 9-6"
        fill="none"
      />
      <path
        fill="url(#mist)"
        d="M0 196Q131 99 203 89c100-12 104 57 204 8L540 44v152"
      />
      <path fill="#9594eb" d="M66 196q112-31 195-83t165-7l114 33v57" />
      <path fill="#6cc6bb" d="M136 196q86-47 155-51c123-7 129-92 249-75v126" />
      <path fill="#349a99" d="M254 196q173-36 286-106v106" />
      <path fill="#655bca" d="M0 196q104-43 203-58t218 58" />
      <path
        fill="#ffedcb"
        d="M194 196q-7-25 90-36 82-8 37-20l-30-7 18-3q110 18 6 37-67 12-61 29"
      />
      {[
        [158, 164, 0.76],
        [191, 160, 0.43],
        [436, 143, 0.74],
        [468, 141, 1.16],
        [508, 156, 0.58],
        [102, 192, 0.42],
      ].map(([x, y, z]) => (
        <g
          key={x}
          transform={"translate(" + x + " " + y + ") scale(" + z + ")"}
        >
          <path fill="#30517e" d="M0-107C-12-103-42-5 0-17c43 0 14-87 0-90" />
          <path
            fill="none"
            strokeWidth="2.5"
            stroke="#9addd0"
            d="M0 0v-83m0 46-13-16m13 2 11-13"
          />
        </g>
      ))}
      <path fill="#464397" d="M0 196q76-46 186 0m164 0q126-67 190-57v57" />
      <g fill="#ffd58b">
        {[63, 81, 109, 138, 412, 456, 490, 525].map((x, i) => (
          <circle
            key={x}
            cx={x}
            cy={x > 400 ? 180 - (x - 400) * 0.21 : 185 - (i % 2) * 6}
            r={i % 2 ? 3 : 2}
          />
        ))}
      </g>
    </svg>
  );
}
