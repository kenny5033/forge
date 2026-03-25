import type { PageServerLoad } from "./$types";
import { API_URI } from "$env/static/private";
import type { LoadEvent } from "@sveltejs/kit";

interface ApiCall<PathParams = object, ReturnType = any> {
  call: (
    fetch: LoadEvent["fetch"],
    pathParams: PathParams,
  ) => Promise<ReturnType>;
}

const Routines: ApiCall<{ id: string }> = {
  call: async (fetch, pathParams) => {
    const url = new URL(`${API_URI}/${pathParams.id}`);
    const res = await fetch(url);
    return await res.json();
  },
};

export const load: PageServerLoad = async ({ fetch }) => {
  const routine = await Routines.call(fetch, { id: "1" });

  return { routine };
};
