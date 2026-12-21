import type { MetadataRoute } from "next";

export default function manifest(): MetadataRoute.Manifest {
  return {
    name: "ParkLink — Smart Vehicle Communication",
    short_name: "ParkLink",
    description: "Your Vehicle. One Scan. Instant Connection.",
    start_url: "/dashboard",
    display: "standalone",
    background_color: "#090d16",
    theme_color: "#16a34a",
    icons: [
      {
        src: "/favicon.ico",
        sizes: "any",
        type: "image/x-icon",
      },
    ],
  };
}
