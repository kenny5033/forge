<script lang="ts">
	import type { Snippet } from "svelte";

  type Props = {content: Snippet, title: string}

  const {content, title}: Props = $props();
</script>

<article>
  <header>{title}</header>
  <div>
    {@render content()}
  </div>
</article>

<style>
article {
  display: flex;
  flex-direction: column;
  padding: 0.5em;
  border: 2px solid var(--forge-orange);
  border-radius: 15px;

  header {
  	color: var(--forge-orange);
  	font-size: 24pt;
  }

  div {
    display: block;
  }
}
</style>
