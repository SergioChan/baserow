<template>
  <Modal
    ref="modal"
    @hidden="hidden"
  >
    <template #actions>
    </template>
    <template #content>
      <div class="box__title">
        <h2 class="row-modal__title">
          {{ heading }}
        </h2>
      </div>
      <ul class="row-modal__field-list margin-bottom-0">
        <li
          v-for="field in defaultValueFields"
          :key="'row-edit-field-' + field.id"
          class="row-modal__field-item"
        >
          <RowEditModalField
            :ref="'field-' + field.id"
            :field="field"
            :can-be-hidden="false"
            :hidden="false"
            :read-only="readOnly"
            :row="row"
            :view="view"
            :table="table"
            :database="database"
            :sortable="false"
            :can-modify-fields="false"
            :all-fields-in-table="allFieldsInTable"
            @update="updateFieldOptionsOfField({ field, values: { default_value: {value: $event.value, field_type: field.type} }})"
          ></RowEditModalField>
        </li>
      </ul>
      <div class="actions">
        <Button type="secondary" :disabled="false" :loading="false" @click="hide">
            {{ $t('action.cancel') }}
        </Button>
        <Button type="primary" :disabled="false" :loading="false">
          {{ $t('defaultRowValuesModal.saveChanges') }}
        </Button>
      </div>
    </template>
    <template #sidebar>
    </template>
  </Modal>
</template>

<script>
import modal from '@baserow/modules/core/mixins/modal'
import RowEditModalField from '@baserow/modules/database/components/row/RowEditModalField'
import { notifyIf } from '@baserow/modules/core/utils/error'

export default {
  name: 'DefaultRowValuesModal',
  components: {
    RowEditModalField,
  },
  mixins: [modal],
  props: {
    database: {
      type: Object,
      required: true,
    },
    table: {
      type: Object,
      required: true,
    },
    view: {
      type: [Object, null],
      required: false,
      default: null,
    },
    allFieldsInTable: {
      type: Array,
      required: true,
    },
    readOnly: {
      type: Boolean,
      required: true,
    },
  },
  emits: [
    'hidden',
  ],
  computed: {
    heading() {
      return this.$t('defaultRowValuesModal.title')
    },
    defaultValueFields() {
      return this.allFieldsInTable.filter((field) => {
        const fieldType = this.$registry.get('field', field.type)
        return fieldType.canSetDefaultViewRowValue()
      })
    },
    row() {
      const fieldOptions = this.$store.getters['page/view/grid/getAllFieldOptions']
      const remapped = Object.fromEntries(
        Object.entries(fieldOptions).map(([key, value]) => {
          const field = this.defaultValueFields.find((field) => field.id == key)
          if (field === undefined) {
            return [`field_${key}`, null]
          }
          const fieldType = this.$registry.get('field', field.type)
          return [`field_${key}`, value?.default_value?.value || fieldType.getEmptyValue(field) ]
        })
      )
      return remapped
    }
  },
  methods: {
    show(...args) {
      this.getRootModal().show(...args)
    },
    hidden(...args) {
      this.$emit('hidden')
    },
    async updateFieldOptionsOfField({ field, values, oldValues }) {
      try {
        await this.$store.dispatch(
           `page/view/${this.view.type}/updateFieldOptionsOfField`,
          {
            field,
            values,
            oldValues,
          }
        )
      } catch (error) {
        notifyIf(error, 'view')
      }
    },
  },
}
</script>
