import type { PageServerLoad } from "./$types";
import { routinesApi } from "$lib/api";

export const load: PageServerLoad = async ({ fetch }) => {
  const routine = await routinesApi.call(fetch, { id: "1" });
  return { routine };
};
